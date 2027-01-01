# Qobuz Connect para Home Assistant

App comunitária não oficial, baseada no [qobuz-proxy](https://github.com/leolobato/qobuz-proxy) v1.8.0 de Leo Lobato. Utiliza o serviço de áudio PulseAudio do Home Assistant.

**Estado:** versão preliminar. A app local original foi testada num HAOS Intel/AMD com um DAC USB Burr-Brown; esta nova embalagem ainda não foi testada em HAOS ou ARM64.

1. Em Definições → Apps → Instalar app → menu → Repositórios, adicionar `https://github.com/eduardocspm/ha-qobuz-connect`.
2. Instalar Qobuz Connect (Community), escolher o nome da coluna e manter o dispositivo de áudio em `default`.
3. Parar primeiro a app local anterior, para evitar conflitos nas portas. Iniciar a nova.
4. Abrir a interface Web, autenticar no Qobuz e seleccionar a coluna no telemóvel.

As credenciais ficam em /data da nova app. Pode ser necessário autenticar novamente, pois a app comunitária tem uma identidade diferente da app local. Não exponhas as portas 8689/8690 à Internet. Não requer modo privilegiado, acesso directo ao Docker ou ao dispositivo USB. A qualidade e a frequência de amostragem finais dependem do serviço PulseAudio e do DAC.

Se não funcionar, parar a nova app e voltar a iniciar a local. Manter cópia de segurança da app original.

## Licença

MIT para esta adaptação (ver [LICENSE](LICENSE)); atribuição ao projecto original em [NOTICE.md](NOTICE.md).
