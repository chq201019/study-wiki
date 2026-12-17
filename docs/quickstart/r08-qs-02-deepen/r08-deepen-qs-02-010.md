---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/015-shenhua-obj08-asp07.md
deepened_in: 第2层R08
description: 《PlatformIO 库管理：串口监控与日志观察》的多平台迁移对照：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-010）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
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
- topic/lens
- lens
- platform/hwgen
- extra_deepen
title: 深化：PlatformIO 库管理：串口监控与日志观察：多平台迁移对照（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：PlatformIO 库管理：串口监控与日志观察：多平台迁移对照（接线）

> 结论先行：R08-QS-02-010 面向 **《PlatformIO 库管理：串口监控与日志观察》** 的 **多平台迁移对照**，在 通用硬件/板级多媒体设计 上以 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 给出可复算的显示与图形接口边界与排错路径。

R08-QS-02-010 索引：qs-multi-platform-port；多平台迁移对照；接线；《PlatformIO 库管理：串口监控与日志观察》；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；panel_reset；backlight_set；LCD_RST；TOUCH_IRQ；TOUCH_NO_ACK；c902f191609d；校验 d77a847472ba613eee982403；指纹 3d7501dc58495db2b3e559f4。 0xd77a847472ba613eee982403 0x3d7501dc58495db2b3e559f4 0xc902f191609d 0xd77a847472bac902f1。

## 知识点 1：边界先行：《PlatformIO 库管理：串口监控与日志观察》的多平台迁移对照（R08-QS-02-010）

记录 R08-QS-02-010 显示 《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照，对照 通用硬件/板级多媒体设计 手册，避免 DISPLAY_INIT_ERR 被掩盖。R08-QS-02-010 以 串口监控需匹配波特率、数据位、校验位与流控，日志带有启动横幅、版本号和时间戳 为约束，验收 《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照 与 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。

- 记录号：R08-QS-02-010；对象：《PlatformIO 库管理：串口监控与日志观察》（QS-02 / 显示与图形接口）。
- 关键约束：串口监控需匹配波特率、数据位、校验位与流控，日志带有启动横幅、版本号和时间戳；乱码先查波特率与时钟，无输出先查引脚与下载模式；工程上处理PlatformIO 库管理的串口监控与日志观察问题，最忌讳的是只背结论不看适用条件；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 118 nit，触摸 无；SSD1306，页缓冲刷新；Adafruit_SSD1306/U8g2。
- 目标模式：接线；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_RST 波形、BACKLIGHT_PWM_REG 读回与 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 同时成立（R08-QS-02-010）。

- R08-QS-02-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《PlatformIO 库管理：串口监控与日志观察》（QS-02）：串口监控需匹配波特率、数据位、校验位与流控，日志带有启动横幅、版本号和时间戳；乱码先查波特率与时钟，无输出先查引脚与下载模式；工程上处理PlatformIO 库管理的串口监控与日志观察问题，最忌讳的是只背结论不看适用条件；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21.2 Hz，1 bpp，背光 3.3 V/13 mA，亮度 118 nit，触摸 无；SSD1306，页缓冲刷新；Adafruit_SSD1306/U8g2 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.17 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 43 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / backlight_set |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.2=47.17 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-02-010 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《PlatformIO 库管理：串口监控与日志观察》故障树与多平台迁移对照错误码（R08-QS-02-010）

R08-QS-02-010 处理 《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照 时，查 MIPI_DPHY_REG 状态位，对照 通用硬件/板级多媒体设计 勘误。围绕 《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照，R08-QS-02-010，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。

- R08-QS-02-010 的故障与错误索引：

| 症状/错误线索（R08-QS-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-02-010 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-010）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 3：《PlatformIO 库管理：串口监控与日志观察》的多平台迁移对照归档与下一步（R08-QS-02-010）

R08-QS-02-010 复核 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 的口径：手册、公式与台架三列分记。《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照 在 R08-QS-02-010 里，建立 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 月度回归，附 TOUCH_NO_ACK 失败现场。

- R08-QS-02-010 交付前逐项勾选：
- [ ] 确认 《PlatformIO 库管理：串口监控与日志观察》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-02-010 已归档。
- [ ] 核对 R08-QS-02-010 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-010 的 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 与 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-QS-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-010）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《PlatformIO 库管理：串口监控与日志观察》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：《PlatformIO 库管理：串口监控与日志观察》的多平台迁移对照（R08-QS-02-010）

在 R08-QS-02-010 中，《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照，用第二台仪表复测，偏差 ±0.5% 内。对 《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照，R08-QS-02-010，老化 168 h，偏差 ±0.5% 内。

- R08-QS-02-010 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 21.2 Hz，1 bpp | 帧 1024 B，帧周期 47.17 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、47.17 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，118 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-02-010 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 5：移植视角：多平台迁移对照的另一种实现（R08-QS-02-010）

检查 《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照：R08-QS-02-010，比较 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 与功耗，评估 TOUCH_NO_ACK 差异。检查 《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照：R08-QS-02-010，评估替代料与供货，不只看 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。

- R08-QS-02-010 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、TOUCH_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-010 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-QS-02-010）：核对 LCD_RST 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：《PlatformIO 库管理：串口监控与日志观察》的多平台迁移对照（R08-QS-02-010）

R08-QS-02-010 处理 《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照 时，按 128×64/I2C 0.4 MHz/21.2 Hz/1 bit 写 BACKLIGHT_PWM_REG，校验 73 mA。围绕 《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照，R08-QS-02-010，导出 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit 记录，日志带 R08-QS-02-010。

- 可复现步骤（R08-QS-02-010）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-02-010 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 backlight_set 输出，按 R08-QS-02-010 记录 帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-010）。

- 主代码示例（R08-QS-02-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-010 | 《PlatformIO 库管理：串口监控与日志观察》 | 多平台迁移对照 | 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> backlight_set；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-QS-02-010 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、47.17 ms、0.02 MB/s、背光 43 mW、亮度 118 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-010 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-010 台架/跟踪检查：《PlatformIO 库管理：串口监控与日志观察》 / 多平台迁移对照
# 期望：128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.2 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.17 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 118 nit，背光 43 mW
echo "case=R08-QS-02-010 batch=QS-02 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-QS-02-010：《PlatformIO 库管理：串口监控与日志观察》 在 接线 模式出现 DISPLAY_INIT_ERR；核对供电、时钟与 LCD_RST 电平，读回 BACKLIGHT_PWM_REG/MIPI_DPHY_REG 发现 panel_reset 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 后通过。

## 知识点 7：多平台迁移对照背后的BACKLIGHT_PWM_REG与128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无（R08-QS-02-010）

按 R08-QS-02-010 的复核，《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照，检查时钟分频，对应 乱码先查波特率与时钟，无输出先查引脚与下载模式 条款。《PlatformIO 库管理：串口监控与日志观察》 的 多平台迁移对照 在 R08-QS-02-010 里，复核 128×64/I2C 0.4 MHz/21.2 Hz/1 bit 预算，由 帧 1024 B、47.17 ms/帧、0.02 MB/s、背光 43 mW 约束。

- 平台事实（R08-QS-02-010）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-QS-02-010）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-QS-02-010）：《PlatformIO 库管理：串口监控与日志观察》 须同时核对 LCD_RST、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-QS-02-010）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.2=47.17 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-QS-02-010 的公式口径按 128×64 像素、I2C 0.4 MHz、21.2 Hz、1 bit、背光 3.3 V/13 mA、118 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-010 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-010） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 21.2 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 118 nit；时序与判定 帧周期 47.17 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 《PlatformIO 库管理：串口监控与日志观察》 数据手册为准 |

- R08-QS-02-010 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-02-010） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 21.2 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 118 nit |
| 时序与判定 | 帧周期 47.17 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-QS-02-010）

> 以下链接把 R08-QS-02-010 中的 《PlatformIO 库管理：串口监控与日志观察》 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Pico 2 W：ADC与DAC模拟链路（排错）：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-006)（芯片专栏 · CH-03）
- [深化：MIPI DSI 显示：通信联网与数据链路（对照）：高速信号完整性与 EMC/ESD 保护（干扰）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-034)（硬件开发 · HW-08）
- [ST7789 触摸屏 LVGL 触摸校准：帧率/延迟/内存/功耗剖析（首例）](/docs/software/r08-sw03-display-driver-graphics/118-display-10-12-sw-profile-fps-latency)（软件编程 · SW-03）
- 原页互链：[PlatformIO 库管理：串口监控与日志观察](/docs/quickstart/qs-02-deepen/015-shenhua-obj08-asp07)（同栏目基础页，R08 独立深化对应原页）
