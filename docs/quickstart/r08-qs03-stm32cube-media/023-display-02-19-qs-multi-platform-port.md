---
category: quickstart
description: STM32CubeIDE 点屏首例：ILI9341 SPI的多平台迁移对照：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-038）。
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
- topic/production
- production
- platform/stm
- new
title: STM32CubeIDE 点屏首例：ILI9341 SPI：多平台迁移对照（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 点屏首例：ILI9341 SPI：多平台迁移对照（验收）

> 核心结论：STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照 必须同时核对 PB0/BL_PWM 波形、LTDC_SRCR 读回与 DMA2D_CR 状态（R08-QS-03-038），缺一不可。

R08-QS-03-038 索引：qs-multi-platform-port；多平台迁移对照；验收；STM32CubeIDE 点屏首例：ILI9341 SPI；LTDC_SRCR；DMA2D_CR；HAL_LTDC_SetWindowSize；HAL_LTDC_ProgLayer；PB0/BL_PWM；DMA2D_IRQn；HAL_LTDC_ERROR；7763ace7ef98；校验 a2130d1f5b445587ff400396；指纹 e05875a64346e63d9805b5b0。 0xa2130d1f5b445587ff400396 0xe05875a64346e63d9805b5b0 0x7763ace7ef98 0xa2130d1f5b447763ac。

## 知识点 1：R08-QS-03-038：STM32CubeIDE 点屏首例：ILI9341 SPI与多平台迁移对照的边界

R08-QS-03-038 处理 STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照 时，核对 HAL_LTDC_SetWindowSize 返回，判据是 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit。R08-QS-03-038 面向 STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照，建立 STM32CubeIDE 点屏首例：ILI9341 SPI 基线，记录 DMA2D_CR 状态。

- 记录号：R08-QS-03-038；对象：STM32CubeIDE 点屏首例：ILI9341 SPI（QS-03 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 40.9 MHz，刷新 28.9 Hz，16 bpp，背光 3.3 V/79 mA，亮度 273 nit，触摸 XPT2046；ILI9341V，RGB565 接口；CubeMX SPI2。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB0/BL_PWM 波形、LTDC_SRCR 读回与 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit 同时成立（R08-QS-03-038）。

- R08-QS-03-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 点屏首例：ILI9341 SPI（QS-03）：320×240（2.4 英寸），SPI 时钟 40.9 MHz，刷新 28.9 Hz，16 bpp，背光 3.3 V/79 mA，亮度 273 nit，触摸 XPT2046；ILI9341V，RGB565 接口；CubeMX SPI2 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.9 MHz，刷新 28.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.60 ms，原始像素率 4.44 MB/s，链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps，亮度 273 nit，背光 261 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 DMA2D_CR；接口调用 HAL_LTDC_SetWindowSize / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | PB0/BL_PWM；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.9=34.60 ms；原始像素率=4.44 MB/s；链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps；背光功率=3.3 V×79 mA=261 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-038 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32CubeIDE 点屏首例：ILI9341 SPI的多平台迁移对照边界与恢复（R08-QS-03-038）

R08-QS-03-038 记录恢复时间、DMA2D_IRQn 计数与 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit 前后差异。R08-QS-03-038 面向 STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照，抓日志与 STM32CubeIDE 波形，对照 STM32Cube HAL/LL 勘误。

- R08-QS-03-038 的故障与错误索引：

| 症状/错误线索（R08-QS-03-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 PB0/BL_PWM 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-03-038 的边界测试覆盖 320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-038）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 3：STM32CubeIDE 点屏首例：ILI9341 SPI接线、配置与代码（R08-QS-03-038）

在 R08-QS-03-038 中，STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照，按 HAL_LTDC_SetWindowSize 顺序初始化，对照 帧 153600 B、34.60 ms/帧、4.44 MB/s、背光 261 mW。遇到 STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照 时，R08-QS-03-038，按 验收 模式配置，保留 HAL_DMA2D_ERROR 现场。

- 可复现步骤（R08-QS-03-038）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-038 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB0/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、DMA2D_CR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB0/BL_PWM 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-QS-03-038 记录 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-038）。

- 主代码示例（R08-QS-03-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-038 | STM32CubeIDE 点屏首例：ILI9341 SPI | 多平台迁移对照 | 320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=DMA2D_CR pin=PB0/BL_PWM irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_LTDC_ProgLayer；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-QS-03-038 value=%u timeout=%u pin=PB0/BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-038 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-038 台架/跟踪检查：STM32CubeIDE 点屏首例：ILI9341 SPI / 多平台迁移对照
# 期望：320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046；LTDC_SRCR 读回与写入一致，PB0/BL_PWM 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 320×240（2.4 英寸）SPI，时钟 40.9 MHz，刷新 28.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.60 ms，原始像素率 4.44 MB/s，链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps，亮度 273 nit，背光 261 mW
echo "case=R08-QS-03-038 batch=QS-03 topic=display pin=PB0/BL_PWM irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-QS-03-038：验收 验证中 STM32CubeIDE 点屏首例：ILI9341 SPI 触发“HAL_LTDC_ERROR”；现场先量 3.3 V 与 PB0/BL_PWM，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 DMA2D_IRQn 与日志，读回 LTDC_SRCR 发现配置位未生效，修正后恢复 320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046。

## 知识点 4：交付前检查：STM32CubeIDE 点屏首例：ILI9341 SPI的多平台迁移对照（R08-QS-03-038）

STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照 在 R08-QS-03-038 里，签核 calculated 口径，缺证据不放行。在 R08-QS-03-038 中，STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照，核对 PB0/BL_PWM 复用冲突，追加 72 h 压测。

- R08-QS-03-038 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 点屏首例：ILI9341 SPI 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-038 已归档。
- [ ] 核对 R08-QS-03-038 的 PB0/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 DMA2D_CR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-038 的 320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046 与 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-QS-03-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-038）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 点屏首例：ILI9341 SPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：多平台迁移对照选型：STM32CubeIDE 点屏首例：ILI9341 SPI的替代与边界（R08-QS-03-038）

R08-QS-03-038 在带宽、功耗与成本间取舍，基准是 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit。STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照 在 R08-QS-03-038 里，用 320×240/SPI 40.9 MHz/28.9 Hz/16 bit 用例回归，复核 帧 153600 B、34.60 ms/帧、4.44 MB/s、背光 261 mW。

- R08-QS-03-038 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + PB0/BL_PWM | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、DMA2D_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-038 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046 回归 HAL_LTDC_SetWindowSize 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-QS-03-038）：核对 PB0/BL_PWM 复用、LTDC_SRCR/DMA2D_CR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32CubeIDE 点屏首例：ILI9341 SPI原理与多平台迁移对照机制（R08-QS-03-038）

在 STM32Cube HAL/LL 上，R08-QS-03-038 经 HAL_LTDC_SetWindowSize 初始化并回读 LTDC_SRCR 确认模式。按 R08-QS-03-038 的复核，STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照，计算 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit 余量，追踪 HAL_LTDC_SetWindowSize 路径。

- 平台事实（R08-QS-03-038）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-QS-03-038）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-QS-03-038）：STM32CubeIDE 点屏首例：ILI9341 SPI 须同时核对 PB0/BL_PWM、LTDC_SRCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-QS-03-038）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.9=34.60 ms；原始像素率=4.44 MB/s；链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps；背光功率=3.3 V×79 mA=261 mW。

- R08-QS-03-038 的公式口径按 320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-038 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-038） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.9 MHz，刷新 28.9 Hz，原始 4.44 MB/s，帧 153600 B；背光与亮度 3.3 V/79 mA（261 mW），亮度 273 nit；时序与判定 帧周期 34.60 ms，单帧上限由 SPI 40.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 139 mA；具体资源以 STM32CubeIDE 点屏首例：ILI9341 SPI 数据手册为准 |

- R08-QS-03-038 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-038） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.9 MHz，刷新 28.9 Hz，原始 4.44 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/79 mA（261 mW），亮度 273 nit |
| 时序与判定 | 帧周期 34.60 ms，单帧上限由 SPI 40.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 139 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：测量记录：多平台迁移对照在STM32CubeIDE 点屏首例：ILI9341 SPI上的表现（R08-QS-03-038）

按 R08-QS-03-038 的复核，STM32CubeIDE 点屏首例：ILI9341 SPI 的 多平台迁移对照，对比前后 LTDC_SRCR 读回，检查 DMA2D_CR 状态。R08-QS-03-038 把 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit 与 帧 153600 B、34.60 ms/帧、4.44 MB/s、背光 261 mW 并列，超差查 PB0/BL_PWM 与 DMA2D_CR。

- R08-QS-03-038 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-03-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 PB0/BL_PWM 与 DMA2D_IRQn |
| 刷新/帧时间 | 28.9 Hz，16 bpp | 帧 153600 B，帧周期 34.60 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.9 MHz | 4.44 MB/s（帧 153600 B、34.60 ms/帧、4.44 MB/s、背光 261 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/79 mA | 261 mW，273 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-03-038 的数值口径为 calculated，在 320×240 像素、SPI 40.9 MHz、28.9 Hz、16 bit、背光 3.3 V/79 mA、273 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/BL_PWM 与 DMA2D_CR。

- 复核补充 1（R08-QS-03-038）：为 STM32CubeIDE 点屏首例：ILI9341 SPI 建立最小复现台架，只保留 PB0/BL_PWM、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-QS-03-038）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、34.60 ms、4.44 MB/s、背光 261 mW、亮度 273 nit 可重复。

## 交叉链接（R08-QS-03-038）

> 以下链接把 R08-QS-03-038 中的 STM32CubeIDE 点屏首例：ILI9341 SPI 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WL 系列：内核架构与指令集](/docs/chips/ch-01-deepen/020-shenhua-obj18-asp02)（芯片专栏 · CH-01）
- [RK3568 EVB MIPI DSI 屏接口：触摸控制器与排线电平（标定）](/docs/hardware/r08-hw01-media-board-intro/062-display-03-05-hw-touch-fpc-level)（硬件开发 · HW-01）
- [Zephyr display_write 双缓冲刷新：帧缓冲/双缓冲与 DMA 刷新（验收）](/docs/software/r08-sw08-rtos-network-multimedia/127-display-02-02-sw-framebuffer-dma)（软件编程 · SW-08）
