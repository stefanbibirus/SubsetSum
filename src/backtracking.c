#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>

typedef struct{
	int *sol;
	int nr;
	int sub;
	int dif;
} Best;

void bt(int *v,int n,int T,int k,int s,int *aux,int cnt,Best *best){
	int d=abs(T-s);
	// salvam sol curenta daca e buna
	if(d<best->dif){
		best->dif=d;
		best->sub=s;
		best->nr=cnt;
		memcpy(best->sol,aux,cnt*sizeof(int));
	}

	//oprim daca am ajuns la final/s a atins T
	if(k==n||s==T) return;

	//caz cu v[k]
	aux[cnt]=k;
	bt(v,n,T,k+1,s+v[k],aux,cnt+1,best);
	//caz fara v[k]
	bt(v,n,T,k+1,s,aux,cnt,best);
}

// dif categorii de teste
const char* get_cat(const char *path){
	if(strstr(path,"tiny")) return "tiny";
	if(strstr(path,"small")) return "small";
	if(strstr(path,"medium")) return "medium";
	if(strstr(path,"large")) return "large";
	return "unknown";
}

//ia nume test din nume fisier
const char* get_test(const char *path){
	static char id[32];
	const char *p=strrchr(path,'/');
	if(p) p++;
	else p=path;

	sscanf(p,"%[^_]",id);
	return id;
}

int main(int argc,char **argv){
	int n,T;
	FILE *f=fopen(argv[1],"r");
	fscanf(f,"%d%d",&n,&T);

	//citire vector
	int *v=malloc(n*sizeof(int));
	for(int i=0;i<n;i++)
		fscanf(f,"%d",&v[i]);
	fclose(f);

	//initializare struct
	Best best;
	best.sol=malloc(n*sizeof(int));
	best.nr=0;
	best.sub=0;
	best.dif=abs(T);

	int *aux=malloc(n*sizeof(int));
	
	//porneste timp
	clock_t t1=clock();
	bt(v,n,T,0,0,aux,0,&best);
	
	//calc timp executie si timp eroare
	clock_t t2=clock();
	double timp=(double)(t2-t1)/CLOCKS_PER_SEC*1000;
	double err=fabs((double)(T-best.sub))/(fabs(T)+1e-9);

	printf("backtracking,%d,%d,%.2f,%d,%.6f,%s,%s\n",n,T,timp,best.sub,err,get_test(argv[1]),get_cat(argv[1]));

	free(v);
	free(aux);
	free(best.sol);

	return 0;
}
