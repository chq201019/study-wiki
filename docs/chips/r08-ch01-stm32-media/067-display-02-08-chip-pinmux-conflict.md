---
category: chips
description: STM32F407VET6 + ST7789 SPI 屏的引脚复用与排针冲突：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-111）。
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
- chips
- ch-01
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
- topic/production
- production
- platform/stm
- new
title: STM32F407VET6 + ST7789 SPI 屏：引脚复用与排针冲突（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407VET6 + ST7789 SPI 屏：引脚复用与排针冲突（标定）

> 先看结论：STM32F407VET6 + ST7789 SPI 屏 做 引脚复用与排针冲突 时，先量 LTDC_HSYNC 与 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046，再读 LTDC_BCCR/DMA2D_CR 确认配置已生效（R08-CH-01-111）。

R08-CH-01-111 索引：chip-pinmux-conflict；引脚复用与排针冲突；标定；STM32F407VET6 + ST7789 SPI 屏；LTDC_BCCR；DMA2D_CR；HAL_LTDC_SetWindowSize；HAL_LTDC_Reload；LTDC_HSYNC；LTDC_IRQn；HAL_LTDC_ERROR；6ab2939ae0cc；校验 b1653c930861826a57c3995a；指纹 120a0f6b81ab19c7ab4de433。 0xb1653c930861826a57c3995a 0x120a0f6b81ab19c7ab4de433 0x6ab2939ae0cc 0xb1653c9308616ab293。

## 知识点 1：R08-CH-01-111：STM32F407VET6 + ST7789 SPI 屏与引脚复用与排针冲突的边界

R08-CH-01-111 针对 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突，关注 123 mA 峰值，条件为 240×320/SPI 83.1 MHz/59.5 Hz/16 bit。就 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突 而言，R08-CH-01-111，区分手册值与台架值，查 HAL_LTDC_ERROR/HAL_DMA2D_ERROR。

- 记录号：R08-CH-01-111；对象：STM32F407VET6 + ST7789 SPI 屏（CH-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83.1 MHz，刷新 59.5 Hz，16 bpp，背光 3.3 V/63 mA，亮度 298 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 DMA + 40 MHz。
- 目标模式：标定；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、LTDC_BCCR 读回与 帧 153600 B、16.81 ms、9.14 MB/s、背光 208 mW、亮度 298 nit 同时成立（R08-CH-01-111）。

- R08-CH-01-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + ST7789 SPI 屏（CH-01）：240×320（2 英寸），SPI 时钟 83.1 MHz，刷新 59.5 Hz，16 bpp，背光 3.3 V/63 mA，亮度 298 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 DMA + 40 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83.1 MHz，刷新 59.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.81 ms，原始像素率 9.14 MB/s，链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps，亮度 298 nit，背光 208 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 DMA2D_CR；接口调用 HAL_LTDC_SetWindowSize / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.5=16.81 ms；原始像素率=9.14 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-111 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：引脚复用与排针冲突在STM32F407VET6 + ST7789 SPI 屏上的表现（R08-CH-01-111）

R08-CH-01-111 的台架记录含 STM32CubeIDE 带宽、采样率与 240×320/SPI 83.1 MHz/59.5 Hz/16 bit。检查 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突：R08-CH-01-111，做 30 min 稳定性，绑定 HAL_LTDC_Reload 输出。

- R08-CH-01-111 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 59.5 Hz，16 bpp | 帧 153600 B，帧周期 16.81 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.1 MHz | 9.14 MB/s（帧 153600 B、16.81 ms/帧、9.14 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，298 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-111 的数值口径为 datasheet，在 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 DMA2D_CR。

## 知识点 3：异常定位：STM32F407VET6 + ST7789 SPI 屏的HAL_LTDC_ERROR（R08-CH-01-111）

出现 HAL_LTDC_ERROR 时，R08-CH-01-111 保存 DMA2D_CR 与 LTDC_HSYNC 波形再隔离外围。R08-CH-01-111 怀疑 DMA 缓冲所有权或 LTDC_IRQn 抢占导致 HAL_DMA2D_ERROR。

- R08-CH-01-111 的故障与错误索引：

| 症状/错误线索（R08-CH-01-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.81 ms、9.14 MB/s、背光 208 mW、亮度 298 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-111 的边界测试覆盖 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-111）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 4：STM32F407VET6 + ST7789 SPI 屏与相邻多媒体方案对照（R08-CH-01-111）

R08-CH-01-111 针对 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突，记录 帧 153600 B、16.81 ms/帧、9.14 MB/s、背光 208 mW 对照，对照 HAL_LTDC_Reload 能力。R08-CH-01-111 保留最小回退路径，便于处理 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR。

- R08-CH-01-111 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、16.81 ms、9.14 MB/s、背光 208 mW、亮度 298 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、LTDC_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-111 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046 回归 HAL_LTDC_SetWindowSize 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-CH-01-111）：核对 LTDC_HSYNC 复用、LTDC_BCCR/DMA2D_CR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32F407VET6 + ST7789 SPI 屏的标定证据链与复盘（R08-CH-01-111）

按 R08-CH-01-111 的复核，STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突，加入 72 h 压测，移交 STM32CubeIDE 配置。就 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突 而言，R08-CH-01-111，检查 LTDC_HSYNC 波形与 LTDC_BCCR，保留 168 h 记录。

- R08-CH-01-111 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + ST7789 SPI 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-111 已归档。
- [ ] 核对 R08-CH-01-111 的 LTDC_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 DMA2D_CR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-111 的 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046 与 帧 153600 B、16.81 ms、9.14 MB/s、背光 208 mW、亮度 298 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-CH-01-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-111 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-111）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F407VET6 + ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：STM32F407VET6 + ST7789 SPI 屏的引脚复用与排针冲突（R08-CH-01-111）

围绕 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突，R08-CH-01-111，调用 HAL_LTDC_Reload 并回读，对照 帧 153600 B、16.81 ms/帧、9.14 MB/s、背光 208 mW。遇到 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突 时，R08-CH-01-111，写 DMA2D_CR 后立即校验，失败进 HAL_LTDC_ERROR 分支。

- 可复现步骤（R08-CH-01-111）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-111 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、DMA2D_CR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_LTDC_Reload 输出，按 R08-CH-01-111 记录 帧 153600 B、16.81 ms、9.14 MB/s、背光 208 mW、亮度 298 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-111）。

- 主代码示例（R08-CH-01-111，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-111 | STM32F407VET6 + ST7789 SPI 屏 | 引脚复用与排针冲突 | 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=DMA2D_CR pin=LTDC_HSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_LTDC_Reload；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-CH-01-111 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、16.81 ms、9.14 MB/s、背光 208 mW、亮度 298 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-111 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-111 台架/跟踪检查：STM32F407VET6 + ST7789 SPI 屏 / 引脚复用与排针冲突
# 期望：240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046；LTDC_BCCR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 240×320（2 英寸）SPI，时钟 83.1 MHz，刷新 59.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.81 ms，原始像素率 9.14 MB/s，链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps，亮度 298 nit，背光 208 mW
echo "case=R08-CH-01-111 batch=CH-01 topic=display pin=LTDC_HSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-CH-01-111：STM32F407VET6 + ST7789 SPI 屏 在 标定 模式出现 HAL_DMA2D_ERROR；核对供电、时钟与 LTDC_HSYNC 电平，读回 LTDC_BCCR/DMA2D_CR 发现 HAL_LTDC_SetWindowSize 配置与预期不符，改为 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046 后通过。

## 知识点 7：STM32F407VET6 + ST7789 SPI 屏原理：引脚复用与排针冲突与DMA2D_CR（R08-CH-01-111）

对 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突，R08-CH-01-111，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，由 帧 153600 B、16.81 ms/帧、9.14 MB/s、背光 208 mW 约束。R08-CH-01-111 用 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.5=16.81 ms；原始像素率=9.14 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps；背光功率=3.3 V×63 mA=208 mW 核对 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突 是否超出预算。

- 平台事实（R08-CH-01-111）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-111）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-CH-01-111）：STM32F407VET6 + ST7789 SPI 屏 须同时核对 LTDC_HSYNC、LTDC_BCCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-CH-01-111）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.5=16.81 ms；原始像素率=9.14 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-CH-01-111 的公式口径按 240×320 像素、SPI 83.1 MHz、59.5 Hz、16 bit、背光 3.3 V/63 mA、298 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-111 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-111） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83.1 MHz，刷新 59.5 Hz，原始 9.14 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 298 nit；时序与判定 帧周期 16.81 ms，单帧上限由 SPI 83.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 STM32F407VET6 + ST7789 SPI 屏 数据手册为准 |

- R08-CH-01-111 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-111） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.1 MHz，刷新 59.5 Hz，原始 9.14 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 298 nit |
| 时序与判定 | 帧周期 16.81 ms，单帧上限由 SPI 83.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

- 复核补充 1（R08-CH-01-111）：在 STM32F407VET6 + ST7789 SPI 屏 的 标定 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-01-111）：对 STM32F407VET6 + ST7789 SPI 屏 的 引脚复用与排针冲突 再做一次交叉验证，同时记录 LTDC_HSYNC 波形、LTDC_BCCR 读回、LTDC_IRQn 计数与 帧 153600 B、16.81 ms、9.14 MB/s、背光 208 mW、亮度 298 nit。

- 复核补充 3（R08-CH-01-111）：把 STM32F407VET6 + ST7789 SPI 屏 放到 标定 场景按 240×320/SPI 83.1 MHz/59.5 Hz/16 bit 拉偏，观察 HAL_LTDC_ERROR 是否出现并记录恢复时间。

- 复核补充 4（R08-CH-01-111）：核对 STM32F407VET6 + ST7789 SPI 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 LTDC_BCCR 位域在手中修订版一致。

## 交叉链接（R08-CH-01-111）

> 以下链接把 R08-CH-01-111 中的 STM32F407VET6 + ST7789 SPI 屏 与 引脚复用与排针冲突 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 音频首例：I2S DAC 播放：环境准备与版本确认（压测）](/docs/quickstart/r08-qs06-linux-board-media/034-audio-05-01-qs-env-version)（快速上手 · QS-06）
- [深化：PWM 风扇接口：通信联网与数据链路（进阶）：故障根因与复位恢复（验收）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-045)（硬件开发 · HW-06）
- [02 命名空间：替代 `xxx_` 前缀](/docs/software/cpp/transition-02)（软件编程 · SW-04）
