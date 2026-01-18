#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>

// amesteca elem vectoruli
void shuffle(int *v,int n){
	for(int i=n-1;i>0;i--){
		int j=rand()%(i+1);
		int t=v[i];
		v[i]=v[j];
		v[j]=t;
	}
}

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
	for(int i=0;i<n;i++)
		fscanf(f,"%d",&v[i]);
	fclose(f);

	srand(time(NULL));

	//initializare best
	int *aux=malloc(n*sizeof(int));
	int best=0;
	int errmin=abs(T);
	int it=1000;

	//porneste timp
	clock_t t1=clock();

	for(int k=0;k<it;k++){
		//copiaza vector
		for(int i=0;i<n;i++)
			aux[i]=v[i];

		shuffle(aux,n);

		int s=0;
		for(int i=0;i<n;i++){
			//adauga el daca se apropie de T
			if(abs(T-(s+aux[i]))<abs(T-s))
				s+=aux[i];
		}

		//calc eroare
		int e=abs(T-s);
		//daca e cea mai buna, retine in best
		if(e<errmin){
			errmin=e;
			best=s;
		}
		//se opreste la solutia perfecta
		if(errmin==0) break;
	}

	//calc timp executie si timp eroare
	clock_t t2=clock();
	double timp=(double)(t2-t1)/CLOCKS_PER_SEC*1000;
	double err=fabs((double)(T-best))/(fabs(T)+1e-9);

	printf("greedy,%d,%d,%.2f,%d,%.6f,%s,%s\n",n,T,timp,best,err,get_test(argv[1]),get_cat(argv[1]));

	free(v);
	free(aux);
	return 0;
}
