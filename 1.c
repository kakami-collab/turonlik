#include<stdio.h>
int main(){
//     int a=1;
//     int n,sum=0;
//     while (a<=7){
//         printf("%d kun>>> ",a);
//         scanf("%d",&n);
//         sum+=n;
//         a++;
//     }
// printf("%d",sum);

int n=1,sum=0;
while (n)
{
    scanf("%d",&n);
    if (n>0){
        sum+=n;
    }
    
}
printf("%d",sum);
}