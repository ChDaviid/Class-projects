public class PruebaString {
    public static void main(String[] args){
        String texto = "Ven Judio copion";
        int numero = 5;

        String mensaje1 = "Pablo palomo"+ texto.length();
        String mensaje2 = "Valor número" + numero;
        
        System.out.println(mensaje1);
        System.out.println(mensaje2);

        System.out.println(mensaje1.toUpperCase());
        System.out.println(mensaje2.toLowerCase());

        final int Edad_minima = 18;
        float edad = Edad_minima; // conversion implicita

        System.out.println(edad);

        double precio = 10.5;
        int precioEntero = (int) precio; // conversion explicita
        System.out.println(precioEntero);

    }
}
