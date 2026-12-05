# References (copy into the report)

Use **IEEE style** below unless your MyPlace template says otherwise.  
In the report text, say our models are **lite / simplified** versions inspired by these papers (not full official code).

Only keep entries you actually mention. Numbering matches a normal report list.

---

## Ready-to-paste IEEE list

[1] E. Agustsson and R. Timofte, “NTIRE 2017 challenge on single image super-resolution: Dataset and study,” in *Proc. IEEE Conf. Comput. Vis. Pattern Recognit. Workshops (CVPRW)*, Jul. 2017, pp. 126–135. [Online]. Available: https://data.vision.ee.ethz.ch/cvl/DIV2K/

[2] O. Ronneberger, P. Fischer, and T. Brox, “U-Net: Convolutional networks for biomedical image segmentation,” in *Medical Image Computing and Computer-Assisted Intervention (MICCAI)*, 2015, pp. 234–241.

[3] K. Zhang, W. Zuo, Y. Chen, D. Meng, and L. Zhang, “Beyond a Gaussian denoiser: Residual learning of deep CNN for image denoising,” *IEEE Trans. Image Process.*, vol. 26, no. 7, pp. 3142–3155, Jul. 2017.

[4] S. W. Zamir *et al.*, “Multi-stage progressive image restoration,” in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, Jun. 2021, pp. 14821–14831.

[5] S. W. Zamir, A. Arora, S. Khan, M. Hayat, F. S. Khan, and M.-H. Yang, “Restormer: Efficient transformer for high-resolution image restoration,” in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2022, pp. 5728–5739.

[6] Z. Wang, A. C. Bovik, H. R. Sheikh, and E. P. Simoncelli, “Image quality assessment: From error visibility to structural similarity,” *IEEE Trans. Image Process.*, vol. 13, no. 4, pp. 600–612, Apr. 2004.

[7] A. Paszke *et al.*, “PyTorch: An imperative style, high-performance deep learning library,” in *Adv. Neural Inf. Process. Syst. (NeurIPS)*, 2019.

[8] I. Goodfellow, Y. Bengio, and A. Courville, *Deep Learning*. Cambridge, MA, USA: MIT Press, 2016. (autoencoder / encoder–decoder background — cite only if you used it)

---

## What each reference is for

| Ref | Use in report for |
|-----|-------------------|
| [1] | DIV2K dataset (academic research use) |
| [2] | U-Net architecture idea |
| [3] | DnCNN residual denoising idea |
| [4] | MPRNet multi-stage idea |
| [5] | Restormer / attention transformer idea |
| [6] | SSIM metric |
| [7] | PyTorch software |
| [8] | Autoencoder basics (optional) |

PSNR is standard (MSE in dB); you can define it in text without an extra paper, or cite a digital image processing textbook if the template wants one.

---

## BibTeX (if your tool needs it)

```bibtex
@InProceedings{Agustsson_2017_CVPR_Workshops,
  author    = {Agustsson, Eirikur and Timofte, Radu},
  title     = {NTIRE 2017 Challenge on Single Image Super-Resolution: Dataset and Study},
  booktitle = {Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR) Workshops},
  month     = {July},
  year      = {2017},
  pages     = {126--135}
}

@InProceedings{Ronneberger2015UNet,
  author    = {Ronneberger, Olaf and Fischer, Philipp and Brox, Thomas},
  title     = {U-Net: Convolutional Networks for Biomedical Image Segmentation},
  booktitle = {Medical Image Computing and Computer-Assisted Intervention (MICCAI)},
  year      = {2015},
  pages     = {234--241}
}

@Article{Zhang2017DnCNN,
  author  = {Zhang, Kai and Zuo, Wangmeng and Chen, Yunjin and Meng, Deyu and Zhang, Lei},
  title   = {Beyond a {Gaussian} Denoiser: Residual Learning of Deep {CNN} for Image Denoising},
  journal = {IEEE Transactions on Image Processing},
  year    = {2017},
  volume  = {26},
  number  = {7},
  pages   = {3142--3155}
}

@InProceedings{Zamir_2021_CVPR,
  author    = {Zamir, Syed Waqas and Arora, Aditya and Khan, Salman and Hayat, Munawar and Khan, Fahad Shahbaz and Yang, Ming-Hsuan and Shao, Ling},
  title     = {Multi-Stage Progressive Image Restoration},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  month     = {June},
  year      = {2021},
  pages     = {14821--14831}
}

@InProceedings{Zamir2022Restormer,
  author    = {Zamir, Syed Waqas and Arora, Aditya and Khan, Salman and Hayat, Munawar and Khan, Fahad Shahbaz and Yang, Ming-Hsuan},
  title     = {Restormer: Efficient Transformer for High-Resolution Image Restoration},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  year      = {2022},
  pages     = {5728--5739}
}

@Article{Wang2004SSIM,
  author  = {Wang, Zhou and Bovik, Alan C. and Sheikh, Hamid R. and Simoncelli, Eero P.},
  title   = {Image Quality Assessment: From Error Visibility to Structural Similarity},
  journal = {IEEE Transactions on Image Processing},
  year    = {2004},
  volume  = {13},
  number  = {4},
  pages   = {600--612}
}

@InProceedings{Paszke2019PyTorch,
  author    = {Paszke, Adam and Gross, Sam and Massa, Francisco and Lerer, Adam and Bradbury, James and Chanan, Gregory and Killeen, Trevor and Lin, Zeming and Gimelshein, Natalia and Antiga, Luca and Desmaison, Alban and Kopf, Andreas and Yang, Edward and DeVito, Zachary and Raison, Martin and Tejani, Alykhan and Chilamkurthy, Sasank and Steiner, Benoit and Fang, Lu and Bai, Junjie and Chintala, Soumith},
  title     = {{PyTorch}: An Imperative Style, High-Performance Deep Learning Library},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year      = {2019}
}

@Book{Goodfellow2016DL,
  author    = {Goodfellow, Ian and Bengio, Yoshua and Courville, Aaron},
  title     = {Deep Learning},
  publisher = {MIT Press},
  year      = {2016}
}
```

---

## Reminder for the report

- Cite **[1]** when you name DIV2K; state academic research use.  
- Cite **[2]–[5]** when you introduce each architecture family.  
- Cite **[6]** if you discuss SSIM; cite **[7]** in methodology/tools.  
- Do **not** claim you re-implemented the full published models.  
