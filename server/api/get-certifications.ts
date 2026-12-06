export default defineEventHandler( async (event) => {
    const data = await useStorage('assets:server').getItem('linkedin_certifications.json')
    
    return {
        data
    }
})
