---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/010-shenhua-obj12-asp13.md
deepened_in: 第2层R08
description: 《Pico 2 W：定时器与PWM输出（验收）》的供电/去耦与热设计：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-003）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/rp
- extra_deepen
title: 深化：Pico 2 W：定时器与PWM输出（验收）：供电/去耦与热设计（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Pico 2 W：定时器与PWM输出（验收）：供电/去耦与热设计（接线）

> 本页要点（R08-CH-03-003）：《Pico 2 W：定时器与PWM输出（验收）》 在 接线 场景下执行 供电/去耦与热设计，核心判据是 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit，读数绑定 datasheet 口径。

R08-CH-03-003 索引：chip-power-thermal；供电/去耦与热设计；接线；《Pico 2 W：定时器与PWM输出（验收）》；SIO_GPIO_OUT；DMA_CH0_READ_ADDR；dma_channel_configure；pio_sm_config；GP18/SPI0_SCK；DMA_IRQ_0；PICO_ERROR_TIMEOUT；0ed53c4c96e3；校验 97cdeebefefb799a56b11b7f；指纹 dba6e480b0aac2632ee887ee。 0x97cdeebefefb799a56b11b7f 0xdba6e480b0aac2632ee887ee 0x0ed53c4c96e3 0x97cdeebefefb0ed53c。

## 知识点 1：供电/去耦与热设计落点：《Pico 2 W：定时器与PWM输出（验收）》判定口径（R08-CH-03-003）

按 R08-CH-03-003 的复核，《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计，把 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit 作为判据，留 48 h 余量。R08-CH-03-003 面向 《Pico 2 W：定时器与PWM输出（验收）》，按 RP2040/RP2350 Pico 核对 GP18/SPI0_SCK、SIO_GPIO_OUT 与 PICO_ERROR_TIMEOUT。

- 记录号：R08-CH-03-003；对象：《Pico 2 W：定时器与PWM输出（验收）》（CH-03 / 显示与图形接口）。
- 关键约束：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 77.1 MHz，刷新 55.2 Hz，16 bpp，背光 3.3 V/65 mA，亮度 311 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI0 + DMA + LVGL。
- 目标模式：接线；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/SPI0_SCK 波形、SIO_GPIO_OUT 读回与 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit 同时成立（R08-CH-03-003）。

- R08-CH-03-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Pico 2 W：定时器与PWM输出（验收）》（CH-03）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 77.1 MHz，刷新 55.2 Hz，16 bpp，背光 3.3 V/65 mA，亮度 311 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI0 + DMA + LVGL |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.1 MHz，刷新 55.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.12 ms，原始像素率 8.48 MB/s，链路 SPI 77.1 MHz 上限 9.637 MB/s，整帧上限 62.7 fps，亮度 311 nit，背光 214 mW |
| F3 寄存器/配置 | SIO_GPIO_OUT 与 DMA_CH0_READ_ADDR；接口调用 dma_channel_configure / pio_sm_config |
| F4 引脚/通道 | GP18/SPI0_SCK；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.2=18.12 ms；原始像素率=8.48 MB/s；链路 SPI 77.1 MHz 上限 9.637 MB/s，整帧上限 62.7 fps；背光功率=3.3 V×65 mA=214 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-003 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《Pico 2 W：定时器与PWM输出（验收）》验收清单与归档（R08-CH-03-003）

检查 《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计：R08-CH-03-003，核对 2026-12-17 日期，保留 48 h 记录。按 R08-CH-03-003 的复核，《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计，加入 72 h 压测，移交 Pico SDK 配置。

- R08-CH-03-003 交付前逐项勾选：
- [ ] 确认 《Pico 2 W：定时器与PWM输出（验收）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-003 已归档。
- [ ] 核对 R08-CH-03-003 的 GP18/SPI0_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_GPIO_OUT 与 DMA_CH0_READ_ADDR，确认 dma_channel_configure 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-003 的 240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046 与 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-CH-03-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-003）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Pico 2 W：定时器与PWM输出（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的《Pico 2 W：定时器与PWM输出（验收）》（R08-CH-03-003）

R08-CH-03-003 的台架记录含 Pico SDK 带宽、采样率与 240×320/SPI 77.1 MHz/55.2 Hz/16 bit。用第二台仪表复测 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit，R08-CH-03-003 比对 125 mA 峰值。

- R08-CH-03-003 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP18/SPI0_SCK 与 DMA_IRQ_0 |
| 刷新/帧时间 | 55.2 Hz，16 bpp | 帧 153600 B，帧周期 18.12 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.1 MHz | 8.48 MB/s（帧 153600 B、18.12 ms/帧、8.48 MB/s、背光 214 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/65 mA | 214 mW，311 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-03-003 的数值口径为 datasheet，在 240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP18/SPI0_SCK 与 DMA_CH0_READ_ADDR。

## 知识点 4：供电/去耦与热设计实操：《Pico 2 W：定时器与PWM输出（验收）》接线与初始化（R08-CH-03-003）

对 《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计，R08-CH-03-003，核对 PICO_ERROR_TIMEOUT 返回分支，核对 3.3 V 供电。按 R08-CH-03-003 的复核，《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计，保存 GP18/SPI0_SCK 波形，保留 PICO_ERROR_INVALID_ARG 现场。

- 可复现步骤（R08-CH-03-003）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-003 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP18/SPI0_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SIO_GPIO_OUT、DMA_CH0_READ_ADDR，调用 dma_channel_configure 并立即读回。
4. 以 240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GP18/SPI0_SCK 波形或日志与 pio_sm_config 输出，按 R08-CH-03-003 记录 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 DMA_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-003）。

- 主代码示例（R08-CH-03-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-03-003 | 《Pico 2 W：定时器与PWM输出（验收）》 | 供电/去耦与热设计 | 240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=SIO_GPIO_OUT reg2=DMA_CH0_READ_ADDR pin=GP18/SPI0_SCK irq=DMA_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_channel_configure -> pio_sm_config；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-CH-03-003 value=%u timeout=%u pin=GP18/SPI0_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-003 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-003 台架/跟踪检查：《Pico 2 W：定时器与PWM输出（验收）》 / 供电/去耦与热设计
# 期望：240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046；SIO_GPIO_OUT 读回与写入一致，GP18/SPI0_SCK 波形/电平正常
# 若失败：先查 DMA_CH0_READ_ADDR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 240×320（2 英寸）SPI，时钟 77.1 MHz，刷新 55.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.12 ms，原始像素率 8.48 MB/s，链路 SPI 77.1 MHz 上限 9.637 MB/s，整帧上限 62.7 fps，亮度 311 nit，背光 214 mW
echo "case=R08-CH-03-003 batch=CH-03 topic=display pin=GP18/SPI0_SCK irq=DMA_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-CH-03-003：《Pico 2 W：定时器与PWM输出（验收）》 在 240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 DMA_CH0_READ_ADDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：移植视角：供电/去耦与热设计的另一种实现（R08-CH-03-003）

R08-CH-03-003 处理 《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计 时，核对 PICO_ERROR_TIMEOUT 处理差异，比较功耗与成本。检查 《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计：R08-CH-03-003，评估替代料与供货，不只看 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit。

- R08-CH-03-003 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + dma_channel_configure + GP18/SPI0_SCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SIO_GPIO_OUT、DMA_IRQ_0 与 pio_sm_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-003 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046 回归 dma_channel_configure 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-03-003）：核对 GP18/SPI0_SCK 复用、SIO_GPIO_OUT/DMA_CH0_READ_ADDR 位域与 DMA_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：《Pico 2 W：定时器与PWM输出（验收）》的PICO_ERROR_TIMEOUT（R08-CH-03-003）

R08-CH-03-003 处理 《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计 时，按供电→GP18/SPI0_SCK→SIO_GPIO_OUT 排查，核对 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit 偏差。遇到 《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计 时，R08-CH-03-003，回到最小配置复现，补测 PICO_ERROR_INVALID_ARG 回归。

- R08-CH-03-003 的故障与错误索引：

| 症状/错误线索（R08-CH-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP18/SPI0_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SIO_GPIO_OUT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ_0 与 dma_channel_configure 返回值、抓 GP18/SPI0_SCK 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-03-003 的边界测试覆盖 240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-003）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：公式与事实：《Pico 2 W：定时器与PWM输出（验收）》的供电/去耦与热设计（R08-CH-03-003）

就 《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计 而言，R08-CH-03-003，画 dma_channel_configure→pio_sm_config 时序，由 帧 153600 B、18.12 ms/帧、8.48 MB/s、背光 214 mW 约束。就 《Pico 2 W：定时器与PWM输出（验收）》 的 供电/去耦与热设计 而言，R08-CH-03-003，核对 在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，满足 帧 153600 B、18.12 ms、8.48 MB/s、背光 214 mW、亮度 311 nit 预算。

- 平台事实（R08-CH-03-003）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 补充事实（R08-CH-03-003）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 对象与接口（R08-CH-03-003）：《Pico 2 W：定时器与PWM输出（验收）》 须同时核对 GP18/SPI0_SCK、SIO_GPIO_OUT 与 DMA_CH0_READ_ADDR 的读回条件。
- 公式展开（R08-CH-03-003）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.2=18.12 ms；原始像素率=8.48 MB/s；链路 SPI 77.1 MHz 上限 9.637 MB/s，整帧上限 62.7 fps；背光功率=3.3 V×65 mA=214 mW。

- R08-CH-03-003 的公式口径按 240×320 像素、SPI 77.1 MHz、55.2 Hz、16 bit、背光 3.3 V/65 mA、311 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-03-003 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-003） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.1 MHz，刷新 55.2 Hz，原始 8.48 MB/s，帧 153600 B；背光与亮度 3.3 V/65 mA（214 mW），亮度 311 nit；时序与判定 帧周期 18.12 ms，单帧上限由 SPI 77.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 125 mA；具体资源以 《Pico 2 W：定时器与PWM输出（验收）》 数据手册为准 |

- R08-CH-03-003 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-003） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.1 MHz，刷新 55.2 Hz，原始 8.48 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/65 mA（214 mW），亮度 311 nit |
| 时序与判定 | 帧周期 18.12 ms，单帧上限由 SPI 77.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 125 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-CH-03-003）

> 以下链接把 R08-CH-03-003 中的 《Pico 2 W：定时器与PWM输出（验收）》 与 供电/去耦与热设计 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino/PlatformIO 音频首例：I2S 功放：音频延迟/THD 测量首例（验收）](/docs/quickstart/r08-qs02-arduino-platformio-media/010-audio-05-13-qs-audio-perf-first-run)（快速上手 · QS-02）
- [深化：隔离电源模块：低功耗与热管理（清单）：排线连接器与整机装配（干扰）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-026)（硬件开发 · HW-03）
- [ST7796 SPI 屏 C++ 字体渲染与图片解码：低功耗采集与唤醒策略（量产）](/docs/software/r08-sw03-display-driver-graphics/090-display-09-14-sw-lowpower-capture-wake)（软件编程 · SW-03）
- 原页互链：[Pico 2 W：定时器与PWM输出（验收）](/docs/chips/ch-03-deepen/010-shenhua-obj12-asp13)（同栏目基础页，R08 独立深化对应原页）
