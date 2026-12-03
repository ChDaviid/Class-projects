public class operadores {
    public static void main(String[] args) {
        double numero1 = 12.5;
        int numero2 = 7;
        double porcentaje = 0.1;
        int dinero = 100;
        int stock = 25;
        
        double importe = numero1 * numero2;
        System.out.println("El importe es: " + importe + "€");

        double importeConDescuento = importe * porcentaje;
        System.out.println("El importe con descuento es: " + importeConDescuento + "€");

        double importefinal = importe - importeConDescuento;
        System.out.println("El importe final es: " + importefinal + "€");

        double dinerorestante = dinero - importefinal;
        System.out.println("El dinero restante es: " + dinerorestante + "€");

        int stockRestante = stock - numero2;
        System.out.println("El stock restante es: " + stockRestante);

        int lote = numero2 / 3;
        System.out.println("El lote es: " + lote);

        int loteRestante = numero2 % 3;
        System.out.println("El lote restante es: " + loteRestante);


    }
}
