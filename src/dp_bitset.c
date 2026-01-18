#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <string.h>
#include <stdbool.h>
#include <math.h>

#define LIM 2000001 //limita sume
#define OFF 1000000 //offset pt sume negative

// dif categorii de teste
const char* get_cat(const char *p){
	if(strstr(p,"tiny")) return "tiny";
	if(strstr(p,"small")) return "small";
	if(strstr(p,"medium")) return "medium";
	if(strstr(p,"large")) return "large";
	return "unknown";
}

//ia nume test din nume fisier
const char* get_test(const char *p){
	static char id[32];
	const char *x=strrchr(p,'/');
	if(x) x++;
	else x=p;
	sscanf(x,"%[^_]",id);
	return id;
}

int main(int argc,char **argv){
	int n,T;
	FILE *f=fopen(argv[1],"r");
	fscanf(f,"%d%d",&n,&T);

	//citire vector
	int *v=malloc(n*sizeof(int));
	int maxs=0;
	for(int i=0;i<n;i++){
		fscanf(f,"%d",&v[i]);
		maxs+=abs(v[i]);
	}
	fclose(f);

	//daca consuma prea multa memorie iese
	if(maxs>1000000){
		printf("dp,%d,%d,0.00,0,1.000000,%s,%s\n",
			   n,T,get_test(argv[1]),get_cat(argv[1]));
		free(v);
		return 0;
	}

	bool *dp=calloc(LIM,sizeof(bool));
	dp[OFF]=true; //suma 0 e posibila

	//porneste timp
	clock_t t1=clock();

	for(int i=0;i<n;i++){
		bool *ndp=malloc(LIM*sizeof(bool));
		//caz unde nu alege v[i]
		memcpy(ndp,dp,LIM*sizeof(bool));

		//caz unde alege v[i]
		for(int s=0;s<LIM;s++){
			if(dp[s]){
				int ns=s+v[i];
				if(ns>=0&&ns<LIM)
					ndp[ns]=true;
			}
		}

		free(dp);
		dp=ndp;
	}

	//cauta suma cea mai apropiata de T
	int best=0;
	int dif=abs(T);

	for(int s=0;s<LIM;s++){
		if(dp[s]){
			int val=s-OFF;
			int d=abs(T-val);
			if(d<dif){
				dif=d;
				best=val;
			}
		}
	}

	//calc timp executie si timp eroare
	clock_t t2=clock();
	double timp=(double)(t2-t1)/CLOCKS_PER_SEC*1000;
	double err=fabs((double)(T-best))/(fabs(T)+1e-9);

	printf("dp,%d,%d,%.2f,%d,%.6f,%s,%s\n",n,T,timp,best,err,get_test(argv[1]),get_cat(argv[1]));

	free(dp);
	free(v);
	return 0;
}
