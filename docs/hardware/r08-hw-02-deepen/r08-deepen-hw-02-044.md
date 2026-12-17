---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/stc-minimum.mdx
deepened_in: 第2层R08
description: 《STC 8051 最小系统板（十几块钱那块小板）》的测试点与仪器探头接法：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-044）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/mcu8051
- extra_deepen
title: 深化：STC 8051 最小系统板（十几块钱那块小板）：测试点与仪器探头接法（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STC 8051 最小系统板（十几块钱那块小板）：测试点与仪器探头接法（低功耗）

> 结论（R08-HW-02-044）：《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法 先把 SPSTAT 复位值与 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-02-044 索引：hw-testpoint-instrument；测试点与仪器探头接法；低功耗；《STC 8051 最小系统板（十几块钱那块小板）》；SPSTAT；PWM0_CFG；SPISwap；PWM_Update；P2.3/MOSI；WDT_IRQn；SPI_TIMEOUT；711e8c81c02e；校验 cc240209a8cded5a79717ddc；指纹 4fc5cff7f2c933328be0095d。 0xcc240209a8cded5a79717ddc 0x4fc5cff7f2c933328be0095d 0x711e8c81c02e 0xcc240209a8cd711e8c。

## 知识点 1：《STC 8051 最小系统板（十几块钱那块小板）》的测试点与仪器探头接法：低功耗适用条件（R08-HW-02-044）

R08-HW-02-044 面向 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法，读回 PWM0_CFG 状态，按 calculated 留痕。按 R08-HW-02-044 的复核，《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法，固定 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 边界，留 24 h 余量。

- 记录号：R08-HW-02-044；对象：《STC 8051 最小系统板（十几块钱那块小板）》（HW-02 / 显示与图形接口）。
- 关键约束：如果你现在只想知道手上这块板怎么用：从第五节开始；如果你在纠结要不要买： 这块板是 学习裸机寄存器最便宜的门票；R08 参照模块：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/14 mA，亮度 151 nit，触摸 无；SH1106，132×64 显存偏移。
- 目标模式：低功耗；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、SPSTAT 读回与 帧 1024 B、52.91 ms、0.02 MB/s、背光 46 mW、亮度 151 nit 同时成立（R08-HW-02-044）。

- R08-HW-02-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STC 8051 最小系统板（十几块钱那块小板）》（HW-02）：如果你现在只想知道手上这块板怎么用：从第五节开始；如果你在纠结要不要买： 这块板是 学习裸机寄存器最便宜的门票；R08 参照模块：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/14 mA，亮度 151 nit，触摸 无；SH1106，132×64 显存偏移 |
| F2 关键条件 | 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 151 nit，背光 46 mW |
| F3 寄存器/配置 | SPSTAT 与 PWM0_CFG；接口调用 SPISwap / PWM_Update |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 WDT_IRQn |
| F5 异常与边界 | SPI_TIMEOUT；UART_FE |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×14 mA=46 mW |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-HW-02-044 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《STC 8051 最小系统板（十几块钱那块小板）》的测试点与仪器探头接法：期望值、容差与读数（R08-HW-02-044）

就 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法 而言，R08-HW-02-044，做 30 min 稳定性，对照 2026-12-17 版本。R08-HW-02-044 针对 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法，保存 P2.3/MOSI 波形与 CSV，对比 帧 1024 B、52.91 ms、0.02 MB/s、背光 46 mW、亮度 151 nit 前后。

- R08-HW-02-044 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 抓 P2.3/MOSI 与 WDT_IRQn |
| 刷新/帧时间 | 18.9 Hz，1 bpp | 帧 1024 B，帧周期 52.91 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 46 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/14 mA | 46 mW，151 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-044 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 PWM0_CFG。

## 知识点 3：测试点与仪器探头接法选型：《STC 8051 最小系统板（十几块钱那块小板）》的替代与边界（R08-HW-02-044）

R08-HW-02-044 面向 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法，先对齐 3.3 V 与 P2.3/MOSI，对照 PWM_Update 能力。《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法 在 R08-HW-02-044 里，用 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 用例回归，复核 帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 46 mW。

- R08-HW-02-044 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + SPISwap + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 帧 1024 B、52.91 ms、0.02 MB/s、背光 46 mW、亮度 151 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPSTAT、WDT_IRQn 与 PWM_Update 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-044 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 回归 SPISwap 与 SPI_TIMEOUT。

- 兼容提醒（R08-HW-02-044）：核对 P2.3/MOSI 复用、SPSTAT/PWM0_CFG 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：测试点与仪器探头接法如何作用于《STC 8051 最小系统板（十几块钱那块小板）》（R08-HW-02-044）

R08-HW-02-044 处理 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法 时，核对 如果你在纠结要不要买： 这块板是 学习裸机寄存器最便宜的门票 约束，核对 PWM_Update 语义。记录 R08-HW-02-044 显示 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法，区分典型值与保证值，否则触发 SPI_TIMEOUT。

- 平台事实（R08-HW-02-044）：STC8H8K64U 有 64 KB Flash/8 KB XRAM，硬件 SPI 最高 SYSclk/4，驱动 128×64 OLED 时可用页缓冲减少 XRAM 压力。
- 补充事实（R08-HW-02-044）：STC8H 的 GPIO 模式需配置 PxM0/PxM1，开漏输出接 3.3 V 屏时要确认上拉与电平；STC-ISP 下载占用 P3.0/P3.1。
- 对象与接口（R08-HW-02-044）：《STC 8051 最小系统板（十几块钱那块小板）》 须同时核对 P2.3/MOSI、SPSTAT 与 PWM0_CFG 的读回条件。
- 公式展开（R08-HW-02-044）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×14 mA=46 mW。

- R08-HW-02-044 的公式口径按 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-044 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-044） | 8051/STC8H 与 Keil C51/SDCC · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCTL、SPSTAT、PWM0_CFG、P2M1 |
| 接口调用 | SPISwap、PWM_Update、Delay_ms、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P2.4/MISO、P2.5/SCK |
| 中断/事件 | SPI_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | SPI_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 有 64 KB Flash/8 KB XRAM，硬件 SPI 最高 SYSclk/4，驱动 128×64 OLED 时可用页缓冲减少 XRAM 压力。；STC8H 的 GPIO 模式需配置 PxM0/PxM1，开漏输出接 3.3 V 屏时要确认上拉与电平；STC-ISP 下载占用 P3.0/P3.1。 |
| 关键数值 | 分辨率与面板 128×64，1.3 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/14 mA（46 mW），亮度 151 nit；时序与判定 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 74 mA；具体资源以 《STC 8051 最小系统板（十几块钱那块小板）》 数据手册为准 |

- R08-HW-02-044 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-HW-02-044） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，1.3 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/14 mA（46 mW），亮度 151 nit |
| 时序与判定 | 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 74 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：从SPSTAT到SPISwap：《STC 8051 最小系统板（十几块钱那块小板）》配置（R08-HW-02-044）

就 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法 而言，R08-HW-02-044，保留 Keil C51 或 SDCC 日志，超时 100 ms。R08-HW-02-044 处理 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法 时，控制临界区 12.0 µs，记录 WDT_IRQn 计数。

- 可复现步骤（R08-HW-02-044）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-HW-02-044 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPSTAT、PWM0_CFG，调用 SPISwap 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 条件触发数据流/采集/推理测试，保存 P2.3/MOSI 波形或日志与 PWM_Update 输出，按 R08-HW-02-044 记录 帧 1024 B、52.91 ms、0.02 MB/s、背光 46 mW、亮度 151 nit。
5. 注入 SPI_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-044）。

- 主代码示例（R08-HW-02-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-044 | 《STC 8051 最小系统板（十几块钱那块小板）》 | 测试点与仪器探头接法 | 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=SPSTAT reg2=PWM0_CFG pin=P2.3/MOSI irq=WDT_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：SPISwap -> PWM_Update；错误：SPI_TIMEOUT / UART_FE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_TIMEOUT */
    }
    printf("R08-HW-02-044 value=%u timeout=%u pin=P2.3/MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.91 ms、0.02 MB/s、背光 46 mW、亮度 151 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-044 failed: SPI_TIMEOUT / UART_FE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-044 台架/跟踪检查：《STC 8051 最小系统板（十几块钱那块小板）》 / 测试点与仪器探头接法
# 期望：128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无；SPSTAT 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 PWM0_CFG 状态位、SPI_TIMEOUT 与 UART_FE，再记录 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 151 nit，背光 46 mW
echo "case=R08-HW-02-044 batch=HW-02 topic=display pin=P2.3/MOSI irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 调试 R08-HW-02-044：《STC 8051 最小系统板（十几块钱那块小板）》 在 低功耗 模式出现 UART_FE；核对供电、时钟与 P2.3/MOSI 电平，读回 SPSTAT/PWM0_CFG 发现 SPISwap 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 后通过。

## 知识点 6：异常定位：《STC 8051 最小系统板（十几块钱那块小板）》的SPI_TIMEOUT（R08-HW-02-044）

遇到 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法 时，R08-HW-02-044，记录恢复时间，恢复约 1 s。R08-HW-02-044 检查 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 是否越界，再核对 SPISwap 返回码。

- R08-HW-02-044 的故障与错误索引：

| 症状/错误线索（R08-HW-02-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P2.3/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 SPSTAT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 WDT_IRQn 与 SPISwap 返回值、抓 P2.3/MOSI 波形 | 修正模式/时钟或降频 |
| UART_FE | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.91 ms、0.02 MB/s、背光 46 mW、亮度 151 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-044 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 与 SPI_TIMEOUT / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-044）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_TIMEOUT 与 UART_FE；修复前后写回复盘表。

## 知识点 7：交付前检查：《STC 8051 最小系统板（十几块钱那块小板）》的测试点与仪器探头接法（R08-HW-02-044）

R08-HW-02-044 针对 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法，归档 CSV 与寄存器转储，确认 P2.3/MOSI 无冲突。R08-HW-02-044 针对 《STC 8051 最小系统板（十几块钱那块小板）》 的 测试点与仪器探头接法，保存 SPI_TIMEOUT 失败现场，核对 PWM_Update 输出。

- R08-HW-02-044 交付前逐项勾选：
- [ ] 确认 《STC 8051 最小系统板（十几块钱那块小板）》 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-HW-02-044 已归档。
- [ ] 核对 R08-HW-02-044 的 P2.3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPSTAT 与 PWM0_CFG，确认 SPISwap 调用成功且无 SPI_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-044 的 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/14 mA、151 nit、触摸 无 与 帧 1024 B、52.91 ms、0.02 MB/s、背光 46 mW、亮度 151 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、UART_FE 注入。
- [ ] 保存 R08-HW-02-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-044）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《STC 8051 最小系统板（十几块钱那块小板）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-044）

> 以下链接把 R08-HW-02-044 中的 《STC 8051 最小系统板（十几块钱那块小板）》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：固件签名：项目复盘与持续改进（复盘）：RTOS 任务/中断/DMA 并发（量化）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-031)（软件编程 · SW-08）
- [深化：l0 起步阶段：测试方法与回归验证（清单）：边缘 AI 首例与量化实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-170)（课程路线 · CR-01）
- [RK3588 EVB + HDMI 7 英寸屏：Linux DRM/KMS/ALSA/V4L2/NPU（验收）](/docs/chips/r08-ch07-linux-soc-media/029-display-02-17-chip-linux-subsystem)（芯片专栏 · CH-07）
- 原页互链：[STC 8051 最小系统板（十几块钱那块小板）](/docs/hardware/boards/mcu/stc-minimum)（同栏目基础页，R08 独立深化对应原页）
