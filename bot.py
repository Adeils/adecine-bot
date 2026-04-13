# Mude o formato do seu banco de dados para (Nome, Link)
filmes_db = {
    'A': [
        ('[Avatar ] (https://t.me/c/3802160028/2)',
        ("Aquaman 2", "https://t.me/seu_canal/11")
    ],
    'B': [
        ("Batman (2022)", "https://t.me/seu_canal/15")
    ],
}

# Substitua a função mostrar_filmes por esta versão:
async def mostrar_filmes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    letra = query.data.split('_')[1]
    lista = filmes_db.get(letra, [])

    if lista:
        keyboard = []
        # Para cada filme na lista, cria um botão que abre o link do vídeo
        for nome, link in lista:
            keyboard.append([InlineKeyboardButton(nome, url=link)])
        
        # Botão para voltar ao menu de letras
        keyboard.append([InlineKeyboardButton("⬅️ Voltar ao Alfabeto", callback_data="voltar")])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text=f"🍿 Filmes com a letra {letra}:", 
            reply_markup=reply_markup
        )
    else:
        keyboard = [[InlineKeyboardButton("⬅️ Voltar", callback_data="voltar")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text=f"❌ Nenhum filme com a letra {letra} ainda.", 
            reply_markup=reply_markup
        )
