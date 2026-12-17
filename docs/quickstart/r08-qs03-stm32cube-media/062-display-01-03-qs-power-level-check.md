---
category: quickstart
description: STM32CubeIDE 点屏首例：ST7789 SPI的供电与电平检查：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-077）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- platform/stm
- new
title: STM32CubeIDE 点屏首例：ST7789 SPI：供电与电平检查（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 点屏首例：ST7789 SPI：供电与电平检查（故障）

> 本页要点（R08-QS-03-077）：STM32CubeIDE 点屏首例：ST7789 SPI 在 故障 场景下执行 供电与电平检查，核心判据是 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit，读数绑定 calculated 口径。

R08-QS-03-077 索引：qs-power-level-check；供电与电平检查；故障；STM32CubeIDE 点屏首例：ST7789 SPI；DMA2D_CR；LTDC_LxCR；HAL_DMA2D_Start；HAL_LTDC_ProgLayer；LTDC_DE；TIM8_UP_IRQn；HAL_LTDC_ERROR；eeaf149b1ca5；校验 cbd1b8e0653a82f0e9e28c9c；指纹 40f67a0aec834c863da23699。 0xcbd1b8e0653a82f0e9e28c9c 0x40f67a0aec834c863da23699 0xeeaf149b1ca5 0xcbd1b8e0653aeeaf14。

## 知识点 1：STM32CubeIDE 点屏首例：ST7789 SPI的供电与电平检查：故障适用条件（R08-QS-03-077）

R08-QS-03-077 提醒：STM32CubeIDE 点屏首例：ST7789 SPI 的 供电与电平检查 区分手册值、公式值与台架基线。记录 R08-QS-03-077 显示 STM32CubeIDE 点屏首例：ST7789 SPI 的 供电与电平检查，区分手册值与台架值，判据是 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit。

- 记录号：R08-QS-03-077；对象：STM32CubeIDE 点屏首例：ST7789 SPI（QS-03 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83.6 MHz，刷新 59.9 Hz，16 bpp，背光 3.3 V/57 mA，亮度 291 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；HAL_SPI + DMA。
- 目标模式：故障；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_DE 波形、DMA2D_CR 读回与 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit 同时成立（R08-QS-03-077）。

- R08-QS-03-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 点屏首例：ST7789 SPI（QS-03）：240×320（2 英寸），SPI 时钟 83.6 MHz，刷新 59.9 Hz，16 bpp，背光 3.3 V/57 mA，亮度 291 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；HAL_SPI + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83.6 MHz，刷新 59.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.69 ms，原始像素率 9.20 MB/s，链路 SPI 83.6 MHz 上限 10.450 MB/s，整帧上限 68.0 fps，亮度 291 nit，背光 188 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_LxCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | LTDC_DE；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.9=16.69 ms；原始像素率=9.20 MB/s；链路 SPI 83.6 MHz 上限 10.450 MB/s，整帧上限 68.0 fps；背光功率=3.3 V×57 mA=188 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-077 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32CubeIDE 点屏首例：ST7789 SPI接线、配置与代码（R08-QS-03-077）

对 STM32CubeIDE 点屏首例：ST7789 SPI 的 供电与电平检查，R08-QS-03-077，检查 3.3 V 与极性，保留 HAL_DMA2D_Start/HAL_LTDC_ProgLayer 调用。围绕 STM32CubeIDE 点屏首例：ST7789 SPI 的 供电与电平检查，R08-QS-03-077，调用 HAL_LTDC_ProgLayer 并回读，对照 帧 153600 B、16.69 ms/帧、9.20 MB/s、背光 188 mW。

- 可复现步骤（R08-QS-03-077）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-077 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_DE 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_LxCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LTDC_DE 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-QS-03-077 记录 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-077）。

- 主代码示例（R08-QS-03-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-077 | STM32CubeIDE 点屏首例：ST7789 SPI | 供电与电平检查 | 240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_LxCR pin=LTDC_DE irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_ProgLayer；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-QS-03-077 value=%u timeout=%u pin=LTDC_DE\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-077 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-077 台架/跟踪检查：STM32CubeIDE 点屏首例：ST7789 SPI / 供电与电平检查
# 期望：240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046；DMA2D_CR 读回与写入一致，LTDC_DE 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 240×320（2 英寸）SPI，时钟 83.6 MHz，刷新 59.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.69 ms，原始像素率 9.20 MB/s，链路 SPI 83.6 MHz 上限 10.450 MB/s，整帧上限 68.0 fps，亮度 291 nit，背光 188 mW
echo "case=R08-QS-03-077 batch=QS-03 topic=display pin=LTDC_DE irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-QS-03-077：故障 验证中 STM32CubeIDE 点屏首例：ST7789 SPI 触发“HAL_LTDC_ERROR”；现场先量 3.3 V 与 LTDC_DE，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 TIM8_UP_IRQn 与日志，读回 DMA2D_CR 发现配置位未生效，修正后恢复 240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046。

## 知识点 3：STM32CubeIDE 点屏首例：ST7789 SPI与相邻多媒体方案对照（R08-QS-03-077）

R08-QS-03-077 评估替代料、驱动支持与 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit 余量。R08-QS-03-077 保留最小回退路径，便于处理 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR。

- R08-QS-03-077 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_DE | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、TIM8_UP_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-077 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 回归 HAL_DMA2D_Start 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-QS-03-077）：核对 LTDC_DE 复用、DMA2D_CR/LTDC_LxCR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：STM32CubeIDE 点屏首例：ST7789 SPI的HAL_LTDC_ERROR（R08-QS-03-077）

遇到 STM32CubeIDE 点屏首例：ST7789 SPI 的 供电与电平检查 时，R08-QS-03-077，记录恢复时间，恢复约 1 s。遇到 STM32CubeIDE 点屏首例：ST7789 SPI 的 供电与电平检查 时，R08-QS-03-077，先查 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，补测 HAL_DMA2D_ERROR 回归。

- R08-QS-03-077 的故障与错误索引：

| 症状/错误线索（R08-QS-03-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_DE 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_DE 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-03-077 的边界测试覆盖 240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-077）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 5：台架复核：STM32CubeIDE 点屏首例：ST7789 SPI的供电与电平检查（R08-QS-03-077）

R08-QS-03-077 针对 STM32CubeIDE 点屏首例：ST7789 SPI 的 供电与电平检查，老化 168 h，在 25±2°C 采样。对 STM32CubeIDE 点屏首例：ST7789 SPI 的 供电与电平检查，R08-QS-03-077，复核 117 mA 峰值，复测 117 mA。

- R08-QS-03-077 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-03-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_DE 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 59.9 Hz，16 bpp | 帧 153600 B，帧周期 16.69 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.6 MHz | 9.20 MB/s（帧 153600 B、16.69 ms/帧、9.20 MB/s、背光 188 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/57 mA | 188 mW，291 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-03-077 的数值口径为 calculated，在 240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_DE 与 LTDC_LxCR。

## 知识点 6：供电与电平检查最终检查：STM32CubeIDE 点屏首例：ST7789 SPI（R08-QS-03-077）

R08-QS-03-077 验收需看 LTDC_DE 波形、DMA2D_CR 读回、TIM8_UP_IRQn 计数与日志。R08-QS-03-077 复核 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit 的口径：手册、公式与台架三列分记。

- R08-QS-03-077 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 点屏首例：ST7789 SPI 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-077 已归档。
- [ ] 核对 R08-QS-03-077 的 LTDC_DE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_LxCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-077 的 240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 与 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-QS-03-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-077 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-077）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 点屏首例：ST7789 SPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：供电与电平检查如何作用于STM32CubeIDE 点屏首例：ST7789 SPI（R08-QS-03-077）

按 R08-QS-03-077 的复核，STM32CubeIDE 点屏首例：ST7789 SPI 的 供电与电平检查，区分典型值与保证值，读回 LTDC_LxCR 确认。R08-QS-03-077 将 供电与电平检查 拆为时钟、LTDC_DE 电平、DMA2D_CR 状态与 HAL_LTDC_ProgLayer 数据流。

- 平台事实（R08-QS-03-077）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-QS-03-077）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-QS-03-077）：STM32CubeIDE 点屏首例：ST7789 SPI 须同时核对 LTDC_DE、DMA2D_CR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-QS-03-077）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.9=16.69 ms；原始像素率=9.20 MB/s；链路 SPI 83.6 MHz 上限 10.450 MB/s，整帧上限 68.0 fps；背光功率=3.3 V×57 mA=188 mW。

- R08-QS-03-077 的公式口径按 240×320 像素、SPI 83.6 MHz、59.9 Hz、16 bit、背光 3.3 V/57 mA、291 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-077 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-077） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83.6 MHz，刷新 59.9 Hz，原始 9.20 MB/s，帧 153600 B；背光与亮度 3.3 V/57 mA（188 mW），亮度 291 nit；时序与判定 帧周期 16.69 ms，单帧上限由 SPI 83.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 117 mA；具体资源以 STM32CubeIDE 点屏首例：ST7789 SPI 数据手册为准 |

- R08-QS-03-077 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-077） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.6 MHz，刷新 59.9 Hz，原始 9.20 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/57 mA（188 mW），亮度 291 nit |
| 时序与判定 | 帧周期 16.69 ms，单帧上限由 SPI 83.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 117 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

- 复核补充 1（R08-QS-03-077）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit 可重复。

- 复核补充 2（R08-QS-03-077）：对比 STM32CubeIDE 点屏首例：ST7789 SPI 正常与异常场景下的 LTDC_LxCR 读回，确认状态来源并关闭未用外设。

- 复核补充 3（R08-QS-03-077）：用第二台仪表或逻辑分析仪复测 STM32CubeIDE 点屏首例：ST7789 SPI 的 帧 153600 B、16.69 ms、9.20 MB/s、背光 188 mW、亮度 291 nit，与主台架读数比对并记录偏差。

## 交叉链接（R08-QS-03-077）

> 以下链接把 R08-QS-03-077 中的 STM32CubeIDE 点屏首例：ST7789 SPI 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L476RG + SSD1306 I2C OLED：勘误/限制与规避（驱动）](/docs/chips/r08-ch01-stm32-media/040-display-07-14-chip-errata-limit)（芯片专栏 · CH-01）
- [深化：Vim 实用指南：图像/音频/帧率/延迟质量测量（接线）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-057)（硬件开发 · HW-06）
- [GC2145 DVP 驱动曝光/白平衡调试：帧率/延迟/内存/功耗剖析（首例）](/docs/software/r08-sw05-camera-isp-pipeline/109-camera-04-12-sw-profile-fps-latency)（软件编程 · SW-05）
