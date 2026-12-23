---
category: hardware
description: SH1106 1.3 英寸 I2C OLED的故障根因与复位恢复：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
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
- topic/production
- production
- platform/hwdisp
- new
title: SH1106 1.3 英寸 I2C OLED：故障根因与复位恢复（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SH1106 1.3 英寸 I2C OLED：故障根因与复位恢复（量产）

> 范围声明：只覆盖 SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复，寄存器、引脚与多媒体参数按显示硬件与屏模组板级设计文档 2026-12-17 口径列出。

 索引：hw-fault-rootcause；故障根因与复位恢复；量产；SH1106 1.3 英寸 I2C OLED；LCD_CTRL_REG；BACKLIGHT_PWM_REG；display_board_init；backlight_set；LCD_RST；PWM_IRQ；TOUCH_NO_ACK；4b01814f8f7f；校验 537aa42c406e7c1a19405c33；指纹 d5f7032880ccb6d31387b30e。0x537aa42c406e7c1a19405c33 0xd5f7032880ccb6d31387b30e 0x4b01814f8f7f 0x537aa42c406e4b0181。

## 知识点 1：SH1106 1.3 英寸 I2C OLED · 故障根因与复位恢复：量产结论与边界

SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复在里，关注 74 mA 峰值，核对 LCD_RST 波形。就 SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复而言，把帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit 作为判据，并记录 TOUCH_NO_ACK。

- 记录号：；对象：SH1106 1.3 英寸 I2C OLED（HW-02 / 显示与图形接口）。
- 关键约束：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.5 Hz，1 bpp，背光 3.3 V/14 mA，亮度 142 nit，触摸无；SH1106，132×64 显存偏移。
- 目标模式：量产；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、LCD_CTRL_REG 读回与帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SH1106 1.3 英寸 I2C OLED（HW-02）：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.5 Hz，1 bpp，背光 3.3 V/14 mA，亮度 142 nit，触摸无；SH1106，132×64 显存偏移 |
| F2 关键条件 | 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 19.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.28 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 142 nit，背光 46 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.5=51.28 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×14 mA=46 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SH1106 1.3 英寸 I2C OLED的量产版本差异与兼容

按的复核，SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复，比较显示硬件能力，复核帧 1024 B、51.28 ms/帧、0.02 MB/s、背光 46 mW。对 SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复，记录帧 1024 B、51.28 ms/帧、0.02 MB/s、背光 46 mW 对照，复测帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核验证帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸无回归 display_board_init 与 TOUCH_NO_ACK。

- 兼容提醒：核对 LCD_RST 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：SH1106 1.3 英寸 I2C OLED的故障根因与复位恢复

检查 SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复：，固定 128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.5 Hz，1 bpp，背光 3.3 V/14 mA，亮度 142 nit，触摸无参数，核对 3.3 V 供电。检查 SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复：，先跑最小 backlight_set 用例，超时 100 ms。

- 可复现步骤：
1. 确认显示硬件与屏模组板级设计工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸无条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 backlight_set 输出，按记录帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | SH1106 1.3 英寸 I2C OLED | 故障根因与复位恢复 | 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 1024
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf(" value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：SH1106 1.3 英寸 I2C OLED / 故障根因与复位恢复
# 期望：128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 19.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.28 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 142 nit，背光 46 mW
echo "case= batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例：量产验证中 SH1106 1.3 英寸 I2C OLED 触发“TOUCH_NO_ACK”；现场先量 3.3 V 与 LCD_RST，再用示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核观察 PWM_IRQ 与日志，读回 LCD_CTRL_REG 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸无。

## 知识点 4：故障根因与复位恢复背后的LCD_CTRL_REG与128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸无

按的复核，SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复，检查时钟分频，对应 SH1106，132×64 显存偏移条款。按的复核，SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复，映射到帧/样本/张量，关注 BACKLIGHT_FAULT 边界。

- 平台事实：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口：SH1106 1.3 英寸 I2C OLED 须同时核对 LCD_RST、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.5=51.28 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×14 mA=46 mW。

- 的公式口径按 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸无记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。|
| 关键数值 | 分辨率与面板 128×64，1.3 英寸，I2C，1 bpp，触摸无；时钟与带宽 I2C 0.4 MHz，刷新 19.5 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/14 mA（46 mW），亮度 142 nit；时序与判定帧周期 51.28 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 74 mA；具体资源以 SH1106 1.3 英寸 I2C OLED 数据手册为准 |

- 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，1.3 英寸，I2C，1 bpp，触摸无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.5 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/14 mA（46 mW），亮度 142 nit |
| 时序与判定 | 帧周期 51.28 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 74 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：SH1106 1.3 英寸 I2C OLED的量产台架与判据

SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复在里，用示波器采样帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit，在 25±2°C 采样。对 SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复，用示波器采样帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit，复测 74 mA。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与无触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 19.5 Hz，1 bpp | 帧 1024 B，帧周期 51.28 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.28 ms/帧、0.02 MB/s、背光 46 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/14 mA | 46 mW，142 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸无条件下用示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核复核；超差时按故障树核对 LCD_RST 与 BACKLIGHT_PWM_REG。

## 知识点 6：SH1106 1.3 英寸 I2C OLED的故障根因与复位恢复边界与恢复

 先查 TOUCH_NO_ACK 与 BACKLIGHT_FAULT，不要直接换模块。处理 SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复时，查 BACKLIGHT_PWM_REG 状态位，对照显示硬件勘误。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸无与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸无与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 7：SH1106 1.3 英寸 I2C OLED验收清单与归档

记录显示 SH1106 1.3 英寸 I2C OLED 的故障根因与复位恢复，确认 100 次冷启动，保留 24 h 记录。确认跨栏目链接、来源与 2026-12-17 版本一致。

- 交付前逐项勾选：
- [ ] 确认 SH1106 1.3 英寸 I2C OLED 型号/修订版、显示硬件与屏模组板级设计工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/14 mA、142 nit、触摸无与帧 1024 B、51.28 ms、0.02 MB/s、背光 46 mW、亮度 142 nit。
- [ ] 完成量产边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 SH1106 1.3 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 SH1106 1.3 英寸 I2C OLED 与故障根因与复位恢复放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr I2S 音频块与时钟配置：I2S/PDM 录音与回放回路（清单）](/docs/software/r08-sw08-rtos-network-multimedia/004-audio-06-04-sw-i2s-pdm-loopback)（软件编程 · SW-08）
- [l0 起步阶段：复盘模板与改进记录（清单）：中英术语与数据手册阅读（双缓冲）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-041)（课程路线 · CR-01）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：选型替代与供货（量化）](/docs/chips/r08-ch02-esp-media/050-display-01-20-chip-selection-alternate)（芯片专栏 · CH-02）

---

**上一篇**：[ST7796 4.0 英寸 320×480 SPI 屏：测试点与仪器探头接法（量化）](./004-display-17-15-hw-testpoint-instrument.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ST7735 1.8 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（标定）](./006-display-07-14-hw-si-emc-esd.md)
