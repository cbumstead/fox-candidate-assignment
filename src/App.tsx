import './App.css'
import CountriesList from './CountriesList'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'

const queryClient = new QueryClient()

function App() {

  return (
    <>
      <section id="center">
        <QueryClientProvider client={queryClient}>
          <CountriesList />
        </QueryClientProvider>
      </section>
    </>
  )
}

export default App
