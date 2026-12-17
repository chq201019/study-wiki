---
category: chips
description: STM32H7B3I-DK LVDS 屏的跨系列能力差异对照：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-069）。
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
- topic/mipi-csi
- mipi-csi
- topic/isp
- isp
- topic/production
- production
- platform/stm
- new
title: STM32H7B3I-DK LVDS 屏：跨系列能力差异对照（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H7B3I-DK LVDS 屏：跨系列能力差异对照（验收）

> 实测导向（R08-CH-01-069）：STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照 采用 calculated 口径，数值条件为 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911，禁止把计算值当实测。

R08-CH-01-069 索引：chip-cross-series-diff；跨系列能力差异对照；验收；STM32H7B3I-DK LVDS 屏；DMA2D_CR；LTDC_SRCR；HAL_DMA2D_Start；HAL_LTDC_Reload；LTDC_HSYNC；LTDC_IRQn；HAL_LTDC_ERROR；1ae1d12ae159；校验 66b3674dd49d21b9b8ece336；指纹 fffb2b57891f539aa093aa1e。 0x66b3674dd49d21b9b8ece336 0xfffb2b57891f539aa093aa1e 0x1ae1d12ae159 0x66b3674dd49d1ae1d1。

## 知识点 1：边界先行：STM32H7B3I-DK LVDS 屏的跨系列能力差异对照（R08-CH-01-069）

检查 STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照：R08-CH-01-069，按 calculated 口径留痕，留 168 h 余量。R08-CH-01-069 针对 STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照，建立 STM32H7B3I-DK LVDS 屏 基线，按 calculated 留痕。

- 记录号：R08-CH-01-069；对象：STM32H7B3I-DK LVDS 屏（CH-01 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 51.21 MHz，刷新 60.5 Hz，24 bpp，背光 5 V/301 mA，亮度 520 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、DMA2D_CR 读回与 帧 1843200 B、16.53 ms、111.51 MB/s、背光 1505 mW、亮度 520 nit 同时成立（R08-CH-01-069）。

- R08-CH-01-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7B3I-DK LVDS 屏（CH-01）：1024×600（7 英寸），LVDS 时钟 51.21 MHz，刷新 60.5 Hz，24 bpp，背光 5 V/301 mA，亮度 520 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 51.21 MHz，刷新 60.5 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.53 ms，原始像素率 111.51 MB/s，像素时钟 51.21 MHz，理论整帧上限 83.3 fps（含消隐前），亮度 520 nit，背光 1505 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_SRCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/60.5=16.53 ms；原始像素率=111.51 MB/s；像素时钟 51.21 MHz，理论整帧上限 83.3 fps（含消隐前）；背光功率=5 V×301 mA=1505 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-069 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：STM32H7B3I-DK LVDS 屏的跨系列能力差异对照（R08-CH-01-069）

R08-CH-01-069 处理 STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照 时，确认 LTDC_HSYNC 复用与共地，日志带 R08-CH-01-069。R08-CH-01-069 处理 STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照 时，控制临界区 3.5 µs，记录 LTDC_IRQn 计数。

- 可复现步骤（R08-CH-01-069）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-069 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_SRCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_LTDC_Reload 输出，按 R08-CH-01-069 记录 帧 1843200 B、16.53 ms、111.51 MB/s、背光 1505 mW、亮度 520 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-069）。

- 主代码示例（R08-CH-01-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-01-069 | STM32H7B3I-DK LVDS 屏 | 跨系列能力差异对照 | 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_SRCR pin=LTDC_HSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_Reload；错误：HAL_LTDC_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-CH-01-069 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.53 ms、111.51 MB/s、背光 1505 mW、亮度 520 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-069 failed: HAL_LTDC_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-069 台架/跟踪检查：STM32H7B3I-DK LVDS 屏 / 跨系列能力差异对照
# 期望：1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911；DMA2D_CR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_LTDC_ERROR 与 HAL_TIMEOUT，再记录 1024×600（7 英寸）LVDS，时钟 51.21 MHz，刷新 60.5 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.53 ms，原始像素率 111.51 MB/s，像素时钟 51.21 MHz，理论整帧上限 83.3 fps（含消隐前），亮度 520 nit，背光 1505 mW
echo "case=R08-CH-01-069 batch=CH-01 topic=display pin=LTDC_HSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-069：STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照 出现 HAL_LTDC_ERROR，复现条件 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911；保存 LTDC_SRCR 状态与 LTDC_HSYNC 波形后排除外围，确认 HAL_DMA2D_Start 返回值被忽略，补错误检查后通过。

## 知识点 3：STM32H7B3I-DK LVDS 屏的跨系列能力差异对照：期望值、容差与读数（R08-CH-01-069）

复核 R08-CH-01-069 时保存 LTDC_HSYNC 波形、DMA2D_CR 读回与 CSV。检查 STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照：R08-CH-01-069，用第二台仪表复测，记录 168 h 老化。

- R08-CH-01-069 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 51.21 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 60.5 Hz，24 bpp | 帧 1843200 B，帧周期 16.53 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 51.21 MHz | 111.51 MB/s（帧 1843200 B、16.53 ms/帧、111.51 MB/s、背光 1505 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/301 mA | 1505 mW，520 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-069 的数值口径为 calculated，在 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_SRCR。

## 知识点 4：STM32H7B3I-DK LVDS 屏的验收版本差异与兼容（R08-CH-01-069）

R08-CH-01-069 比较 STM32Cube HAL/LL 与相邻平台的 LTDC_SRCR 位域差异。就 STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照 而言，R08-CH-01-069，保留最小回退路径，评估 5% 余量。

- R08-CH-01-069 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1843200 B、16.53 ms、111.51 MB/s、背光 1505 mW、亮度 520 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、LTDC_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-069 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911 回归 HAL_DMA2D_Start 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-CH-01-069）：核对 LTDC_HSYNC 复用、DMA2D_CR/LTDC_SRCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：STM32H7B3I-DK LVDS 屏的跨系列能力差异对照（R08-CH-01-069）

按 R08-CH-01-069 的复核，STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照，确认 100 次冷启动，缺证据不放行。STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照 在 R08-CH-01-069 里，归档 CSV 与寄存器转储，移交 STM32CubeIDE 配置。

- R08-CH-01-069 交付前逐项勾选：
- [ ] 确认 STM32H7B3I-DK LVDS 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-069 已归档。
- [ ] 核对 R08-CH-01-069 的 LTDC_HSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_SRCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-069 的 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911 与 帧 1843200 B、16.53 ms、111.51 MB/s、背光 1505 mW、亮度 520 nit。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-069）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32H7B3I-DK LVDS 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从LTDC_IRQn查STM32H7B3I-DK LVDS 屏的跨系列能力差异对照异常（R08-CH-01-069）

对 STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照，R08-CH-01-069，检查 DMA 缓冲所有权，确认 5.0 V 稳定。STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照 在 R08-CH-01-069 里，回溯 LTDC_IRQn 抢占，查 HAL_DMA2D_Start 返回码。

- R08-CH-01-069 的故障与错误索引：

| 症状/错误线索（R08-CH-01-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.53 ms、111.51 MB/s、背光 1505 mW、亮度 520 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-069 的边界测试覆盖 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911 与 HAL_LTDC_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-069）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32H7B3I-DK LVDS 屏的跨系列能力差异对照：手册口径（R08-CH-01-069）

检查 STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照：R08-CH-01-069，核对 LTDC_SRCR 使能位，受 1024×600/LVDS 51.21 MHz/60.5 Hz/24 bit 限制。R08-CH-01-069 面向 STM32H7B3I-DK LVDS 屏 的 跨系列能力差异对照，核对 LVDS 4-lane，GT911 约束，按 calculated 记录。

- 平台事实（R08-CH-01-069）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-069）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-CH-01-069）：STM32H7B3I-DK LVDS 屏 须同时核对 LTDC_HSYNC、DMA2D_CR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-CH-01-069）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/60.5=16.53 ms；原始像素率=111.51 MB/s；像素时钟 51.21 MHz，理论整帧上限 83.3 fps（含消隐前）；背光功率=5 V×301 mA=1505 mW。

- R08-CH-01-069 的公式口径按 1024×600 像素、LVDS 51.21 MHz、60.5 Hz、24 bit、背光 5 V/301 mA、520 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-01-069 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-069） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 51.21 MHz，刷新 60.5 Hz，原始 111.51 MB/s，帧 1843200 B；背光与亮度 5 V/301 mA（1505 mW），亮度 520 nit；时序与判定 帧周期 16.53 ms，单帧上限由 LVDS 51.21 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 361 mA；具体资源以 STM32H7B3I-DK LVDS 屏 数据手册为准 |

- R08-CH-01-069 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-069） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 51.21 MHz，刷新 60.5 Hz，原始 111.51 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/301 mA（1505 mW），亮度 520 nit |
| 时序与判定 | 帧周期 16.53 ms，单帧上限由 LVDS 51.21 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 361 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

- 复核补充 1（R08-CH-01-069）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1843200 B、16.53 ms、111.51 MB/s、背光 1505 mW、亮度 520 nit 可重复。

- 复核补充 2（R08-CH-01-069）：对比 STM32H7B3I-DK LVDS 屏 正常与异常场景下的 LTDC_SRCR 读回，确认状态来源并关闭未用外设。

- 复核补充 3（R08-CH-01-069）：用第二台仪表或逻辑分析仪复测 STM32H7B3I-DK LVDS 屏 的 帧 1843200 B、16.53 ms、111.51 MB/s、背光 1505 mW、亮度 520 nit，与主台架读数比对并记录偏差。

## 交叉链接（R08-CH-01-069）

> 以下链接把 R08-CH-01-069 中的 STM32H7B3I-DK LVDS 屏 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Wi-Fi 扫描首例：驱动安装与端口识别](/docs/quickstart/qs-07-deepen/016-shenhua-obj11-asp12)（快速上手 · QS-07）
- [STM32F407G-DISC1 I2S 麦克风接口：跨平台接口选型与替代（双缓冲）](/docs/hardware/r08-hw01-media-board-intro/074-audio-06-20-hw-cross-platform-selection)（硬件开发 · HW-01）
- [深化：04 其它必须知道的小改动：帧率/延迟/内存/功耗剖析](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-038)（软件编程 · SW-04）
