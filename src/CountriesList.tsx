import { useQuery } from '@tanstack/react-query'
import Countries from './Countries'
import type { CountryType } from './types/CountryType'


export default function CountriesList() {
    const { isPending, error, data:countriesData, isFetching } = useQuery({
      queryKey: ['countriesData'],
      queryFn: async () => {
        const response = await fetch('https://restcountries.com/v3.1/all?fields=ccn3,name,flags')
        return await response.json() as CountryType[]
      },
    })

    const countries = countriesData as CountryType[]
  
    return (
      <div>
        {isFetching && <div>Fetching...</div>}
        {isPending && <div>Loading...</div>}
        {error && <div>Error: {error.message}</div>}
        {countries && (
            <Countries countries={countries} />

        )}
      </div>
    )
  }