# Ceng101-client-serve

Mehmet Yiğit KAYA
260444035

Programın çalıştırılması için server çalıştırılıp ardından client çalıştırılmalıdır.

*Sunucu tarafında bind, listen ve accept ne işe yarar?
    -bind: Oluşturulan TCP soketini belirli bir IP adresi ve porta sabitler; böylece istemcilerin sunucuyu bulabileceği adres tanımlanır.
    -listen: Soketi pasif/dinleme moduna alır ve gelen bağlantı isteklerini kabul etmeye hazırlar. Parametredeki 1 değeri, sunucu henüz accept ile almamışken kuyrukta bekleyebilecek bağlantı isteği sınırını ifade eder.
    -accept: Kuyruktaki bağlantı isteğini onaylar ve o istemciyle özel veri alışverişi yapılacak yeni bir soket (client) ile istemcinin adres/port bilgisini döndürür.

*İstemci sunucu çalışmıyorken bağlanmaya çalışırsa ne olur?
    -Beklenen davranış: İşletim sistemi portunda dinleyen bir süreç bulamadığı için bağlantı reddedilir.

*Sunucu bir istemciyle konuşurken ikinci bir istemci bağlanmaya çalışırsa ne olur?
    -sunucu o an ikinci bir accept() çağrısında beklemediği için bloklanır (askıda kalır).
