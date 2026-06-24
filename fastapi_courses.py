from fastapi import APIRouter, FastAPI, HTTPException, status
from pydantic import BaseModel, RootModel


app = FastAPI()
router = APIRouter(prefix='/api/v1/courses', tags=['courses-service'])


class CourseIn(BaseModel):
    title:str
    max_score: int
    min_score: int
    description:str


class CourseOut(CourseIn):
    id: int


class CoursesStore(RootModel):
    root: list[CourseOut]

    def get_id(self):
        return len(self.root) + 1

    def find(self, course_id: int) -> tuple[int, CourseOut] | None:
        for i, course in enumerate(self.root):
            if course.id == course_id:
                return i, course
        return None
    
    def add(self, course: CourseIn):
        course = CourseOut(**course.model_dump(), id=self.get_id())
        self.root.append(course)
        return course
    
    def put(self, course_id: int, course: CourseIn):
        result = self.find(course_id)
        if not result:
            return None
        course_out = CourseOut(**course.model_dump(), id=course_id)
        self.root[result[0]] = course_out
        return course_out
    
    def delete(self, course_id: int):
        result = self.find(course_id)
        if not result:
            return None
        return self.root.pop(result[0])
    

courses_store = CoursesStore(root=[])


@router.post('', response_model=CourseOut, status_code=status.HTTP_201_CREATED)
def create_course(course: CourseIn):
    return courses_store.add(course)


@router.get('', response_model=list[CourseOut])
def get_courses():
    return courses_store.root


@router.get('/{course_id}', response_model=CourseOut)
def get_course(course_id: int):
    course = courses_store.find(course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Course with {course_id} not found.'
        )
    return course[1]


@router.put('/{course_id}', response_model=CourseOut)
def put_course(course_id: int, course: CourseIn):
    if course := courses_store.put(course_id, course):
        return course
    raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Course with {course_id} not found.'
        )


@router.delete('/{course_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: int):
    if not courses_store.delete(course_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Course with {course_id} not found.'
        )


app.include_router(router)
