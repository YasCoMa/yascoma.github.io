export default defineEventHandler( async (event) => {
    const data = await useStorage('assets:server').getItem('filtered_repo_data.json')
    
    return {
        data
    }
})
