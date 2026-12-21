import client from './client';

/**
 * Fetch authenticated user profile details
 */
export const getUserProfile = async () => {
  const response = await client.get('/getUserProfile');
  return response.data; // { response: { Full_Name, Username, Email, Highest_Class, Career_goal, University, CGPA } }
};

/**
 * Edit user profile field
 * @param {string} whatToEdit - Field name (Full_Name, Username, Highest_Class, Career_goal, University, CGPA)
 * @param {string|number} changedValue - New value
 */
export const editProfile = async (whatToEdit, changedValue) => {
   
  let input= {
      what_to_edit: whatToEdit,
      changed_value: changedValue,
    };
  const response = await client.patch('/EditProfile',input);
  return response.data;
};

/**
 * Update user resume PDF file
 * @param {File} newResumeFile
 * @param {boolean} is_primary
 */
export const editResume = async (newResumeFile, is_primary) => {
  const formData = new FormData();
  formData.append('newResume', newResumeFile);
  const input={"is_primary": is_primary}

  const response = await client.put('/UploadAnother_Resume', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
    params: input
  });
  return response.data;
};

/**
 * Fetch all resumes uploaded by the authenticated user (filtered by username on the backend)
 */
export const getUserResumes = async () => {
  const response = await client.get('/getResume');
  return response.data; // { response: [{ File_Name, Resume_signed_url, is_Primary, idx, Uploaded_at, ... }] }
};

/**
 * Update user profile picture
 * @param {File} newPictureFile
 */
export const editProfilePic = async (newPictureFile) => {
  const formData = new FormData();
  formData.append('newPicture', newPictureFile);

  const response = await client.put('/EditprofilePic', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
};

/**
 * Delete an uploaded resume
 * @param {string} filePath - File_path of the resume (from /getResume)
 */
export const deleteResume = async (filePath) => {
  const response = await client.delete('/deleteResume', {
    params: { file_path: filePath },
  });
  return response.data;
};
