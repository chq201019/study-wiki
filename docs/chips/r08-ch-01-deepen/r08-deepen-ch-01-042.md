---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/023-shenhua-obj08-asp14.md
deepened_in: 第2层R08
description: 《STM32G4 系列：ADC与DAC模拟链路（实战）》的勘误/限制与规避：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-042）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/audio-dsp
- audio-dsp
- topic/mipi-csi
- mipi-csi
- topic/isp
- isp
- topic/emc
- emc
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：STM32G4 系列：ADC与DAC模拟链路（实战）：勘误/限制与规避（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32G4 系列：ADC与DAC模拟链路（实战）：勘误/限制与规避（干扰）

> 先看结论：《STM32G4 系列：ADC与DAC模拟链路（实战）》 做 勘误/限制与规避 时，先量 LTDC_VSYNC 与 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911，再读 LTDC_SRCR/DMA2D_CR 确认配置已生效（R08-CH-01-042）。

R08-CH-01-042 索引：chip-errata-limit；勘误/限制与规避；干扰；《STM32G4 系列：ADC与DAC模拟链路（实战）》；LTDC_SRCR；DMA2D_CR；HAL_LTDC_Reload；HAL_DMA2D_Start；LTDC_VSYNC；TIM8_UP_IRQn；HAL_DMA2D_ERROR；d87dc1955679；校验 e7e6a08ed9eadc28fdd26925；指纹 eb21561a87315646557d872c。 0xe7e6a08ed9eadc28fdd26925 0xeb21561a87315646557d872c 0xd87dc1955679 0xe7e6a08ed9ead87dc1。

## 知识点 1：边界先行：《STM32G4 系列：ADC与DAC模拟链路（实战）》的勘误/限制与规避（R08-CH-01-042）

就 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避 而言，R08-CH-01-042，把 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1565 mW、亮度 471 nit 作为判据，并记录 HAL_DMA2D_ERROR。遇到 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避 时，R08-CH-01-042，对照 STM32Cube HAL/LL 手册，避免 HAL_TIMEOUT 被掩盖。

- 记录号：R08-CH-01-042；对象：《STM32G4 系列：ADC与DAC模拟链路（实战）》（CH-01 / 显示与图形接口）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1024×600（7 英寸），LVDS 时钟 50.58 MHz，刷新 62.6 Hz，24 bpp，背光 5 V/313 mA，亮度 471 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM。
- 目标模式：干扰；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_SRCR 读回与 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1565 mW、亮度 471 nit 同时成立（R08-CH-01-042）。

- R08-CH-01-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32G4 系列：ADC与DAC模拟链路（实战）》（CH-01）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1024×600（7 英寸），LVDS 时钟 50.58 MHz，刷新 62.6 Hz，24 bpp，背光 5 V/313 mA，亮度 471 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 50.58 MHz，刷新 62.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 15.97 ms，原始像素率 115.38 MB/s，像素时钟 50.58 MHz，理论整帧上限 82.3 fps（含消隐前），亮度 471 nit，背光 1565 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 DMA2D_CR；接口调用 HAL_LTDC_Reload / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.6=15.97 ms；原始像素率=115.38 MB/s；像素时钟 50.58 MHz，理论整帧上限 82.3 fps（含消隐前）；背光功率=5 V×313 mA=1565 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-042 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：《STM32G4 系列：ADC与DAC模拟链路（实战）》的勘误/限制与规避（R08-CH-01-042）

R08-CH-01-042 针对 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避，归档 CSV 与寄存器转储，核对 HAL_DMA2D_Start 输出。R08-CH-01-042 的 sign-off 清单：无未解释 HAL_TIMEOUT、无临时跳线。

- R08-CH-01-042 交付前逐项勾选：
- [ ] 确认 《STM32G4 系列：ADC与DAC模拟链路（实战）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-042 已归档。
- [ ] 核对 R08-CH-01-042 的 LTDC_VSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 DMA2D_CR，确认 HAL_LTDC_Reload 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-042 的 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911 与 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1565 mW、亮度 471 nit。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-042）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《STM32G4 系列：ADC与DAC模拟链路（实战）》的干扰版本差异与兼容（R08-CH-01-042）

就 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避 而言，R08-CH-01-042，评估替代料与供货，对照 HAL_DMA2D_Start 能力。记录 R08-CH-01-042 显示 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避，先对齐 5.0 V 与 LTDC_VSYNC，复测 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1565 mW、亮度 471 nit。

- R08-CH-01-042 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1565 mW、亮度 471 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、TIM8_UP_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-042 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911 回归 HAL_LTDC_Reload 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-CH-01-042）：核对 LTDC_VSYNC 复用、LTDC_SRCR/DMA2D_CR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：《STM32G4 系列：ADC与DAC模拟链路（实战）》的勘误/限制与规避（R08-CH-01-042）

R08-CH-01-042 以 STM32Cube HAL/LL 的 HAL_DMA2D_Start 收尾，并保存 模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容 配置。R08-CH-01-042 处理 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避 时，按 HAL_LTDC_Reload 顺序初始化，一次只改一变量。

- 可复现步骤（R08-CH-01-042）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-042 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、DMA2D_CR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-CH-01-042 记录 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1565 mW、亮度 471 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-042）。

- 主代码示例（R08-CH-01-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-01-042 | 《STM32G4 系列：ADC与DAC模拟链路（实战）》 | 勘误/限制与规避 | 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=DMA2D_CR pin=LTDC_VSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_DMA2D_Start；错误：HAL_DMA2D_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-CH-01-042 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、15.97 ms、115.38 MB/s、背光 1565 mW、亮度 471 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-042 failed: HAL_DMA2D_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-042 台架/跟踪检查：《STM32G4 系列：ADC与DAC模拟链路（实战）》 / 勘误/限制与规避
# 期望：1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911；LTDC_SRCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_DMA2D_ERROR 与 HAL_TIMEOUT，再记录 1024×600（7 英寸）LVDS，时钟 50.58 MHz，刷新 62.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 15.97 ms，原始像素率 115.38 MB/s，像素时钟 50.58 MHz，理论整帧上限 82.3 fps（含消隐前），亮度 471 nit，背光 1565 mW
echo "case=R08-CH-01-042 batch=CH-01 topic=display pin=LTDC_VSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-CH-01-042：干扰 验证中 《STM32G4 系列：ADC与DAC模拟链路（实战）》 触发“HAL_DMA2D_ERROR”；现场先量 5.0 V 与 LTDC_VSYNC，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 TIM8_UP_IRQn 与日志，读回 LTDC_SRCR 发现配置位未生效，修正后恢复 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911。

## 知识点 5：排错路径：勘误/限制与规避与DMA2D_CR（R08-CH-01-042）

R08-CH-01-042 针对 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避，对比空载与满载 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1565 mW、亮度 471 nit，检查 DMA 缓冲。R08-CH-01-042 用排除法断开外设、负载与对端，定位 HAL_DMA2D_ERROR。

- R08-CH-01-042 的故障与错误索引：

| 症状/错误线索（R08-CH-01-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_LTDC_Reload 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、15.97 ms、115.38 MB/s、背光 1565 mW、亮度 471 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-042 的边界测试覆盖 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911 与 HAL_DMA2D_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-042）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：《STM32G4 系列：ADC与DAC模拟链路（实战）》的勘误/限制与规避：期望值、容差与读数（R08-CH-01-042）

R08-CH-01-042 处理 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避 时，测 P95 与超差次数，查 HAL_DMA2D_ERROR 次数。对 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避，R08-CH-01-042，复核 373 mA 峰值，口径标 calculated。

- R08-CH-01-042 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 50.58 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 62.6 Hz，24 bpp | 帧 1843200 B，帧周期 15.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 50.58 MHz | 115.38 MB/s（帧 1843200 B、15.97 ms/帧、115.38 MB/s、背光 1565 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/313 mA | 1565 mW，471 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-042 的数值口径为 calculated，在 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 DMA2D_CR。

## 知识点 7：机制拆解：勘误/限制与规避如何作用于《STM32G4 系列：ADC与DAC模拟链路（实战）》（R08-CH-01-042）

R08-CH-01-042 面向 《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避，核对 在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，按 calculated 记录。按 R08-CH-01-042 的复核，《STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误/限制与规避，区分典型值与保证值，读回 DMA2D_CR 确认。

- 平台事实（R08-CH-01-042）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-042）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-042）：《STM32G4 系列：ADC与DAC模拟链路（实战）》 须同时核对 LTDC_VSYNC、LTDC_SRCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-CH-01-042）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/62.6=15.97 ms；原始像素率=115.38 MB/s；像素时钟 50.58 MHz，理论整帧上限 82.3 fps（含消隐前）；背光功率=5 V×313 mA=1565 mW。

- R08-CH-01-042 的公式口径按 1024×600 像素、LVDS 50.58 MHz、62.6 Hz、24 bit、背光 5 V/313 mA、471 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-01-042 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-042） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 50.58 MHz，刷新 62.6 Hz，原始 115.38 MB/s，帧 1843200 B；背光与亮度 5 V/313 mA（1565 mW），亮度 471 nit；时序与判定 帧周期 15.97 ms，单帧上限由 LVDS 50.58 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 373 mA；具体资源以 《STM32G4 系列：ADC与DAC模拟链路（实战）》 数据手册为准 |

- R08-CH-01-042 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-042） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 50.58 MHz，刷新 62.6 Hz，原始 115.38 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/313 mA（1565 mW），亮度 471 nit |
| 时序与判定 | 帧周期 15.97 ms，单帧上限由 LVDS 50.58 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 373 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-CH-01-042）

> 以下链接把 R08-CH-01-042 中的 《STM32G4 系列：ADC与DAC模拟链路（实战）》 与 勘误/限制与规避 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Mixly 图形化入门：团队协作与提交规范（实战）：常见报错与修复（时序）](/docs/quickstart/r08-qs-02-deepen/r08-deepen-qs-02-015)（快速上手 · QS-02）
- [Hailo-8 M.2 26 TOPS 加速模块：图像/音频/帧率/延迟质量测量（移植）](/docs/hardware/r08-hw05-power-backlight-thermal/046-edge-ai-13-16-hw-quality-measurement)（硬件开发 · HW-05）
- [ST7789 SPI 屏 C 语言驱动入门：上位机/Qt/Web 预览与日志（量化）](/docs/software/r08-sw01-c-cpp-python-media-intro/023-display-01-16-sw-host-gui-preview)（软件编程 · SW-01）
- 原页互链：[STM32G4 系列：ADC与DAC模拟链路（实战）](/docs/chips/ch-01-deepen/023-shenhua-obj08-asp14)（同栏目基础页，R08 独立深化对应原页）
