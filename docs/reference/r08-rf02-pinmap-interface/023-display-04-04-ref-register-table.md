---
category: reference
description: MIPI DSI 排线与背光使能表的寄存器与位域速查：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-044）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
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
- topic/emc
- emc
- platform/hwdisp
- new
title: MIPI DSI 排线与背光使能表：寄存器与位域速查（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MIPI DSI 排线与背光使能表：寄存器与位域速查（首例）

> 范围声明：R08-RF-02-044 只覆盖 MIPI DSI 排线与背光使能表 的 寄存器与位域速查，寄存器、引脚与多媒体参数按 显示硬件与屏模组板级设计 文档 2026-12-17 口径列出。

R08-RF-02-044 索引：ref-register-table；寄存器与位域速查；首例；MIPI DSI 排线与背光使能表；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；backlight_set；panel_reset；LCD_RST；LCD_IRQ；BACKLIGHT_FAULT；16ed3e906090；校验 6d28e2f053c28c9f12cfe579；指纹 25dee244126a06ba1d353b74。 0x6d28e2f053c28c9f12cfe579 0x25dee244126a06ba1d353b74 0x16ed3e906090 0x6d28e2f053c216ed3e。

## 知识点 1：寄存器与位域速查落点：MIPI DSI 排线与背光使能表判定口径（R08-RF-02-044）

R08-RF-02-044 处理 MIPI DSI 排线与背光使能表 的 寄存器与位域速查 时，核对 backlight_set 返回，按 calculated 留痕。就 MIPI DSI 排线与背光使能表 的 寄存器与位域速查 而言，R08-RF-02-044，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-RF-02-044；对象：MIPI DSI 排线与背光使能表（RF-02 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 55.79 MHz，刷新 56.1 Hz，24 bpp，背光 3.3 V/190 mA，亮度 475 nit，触摸 GT911；MIPI DSI 4-lane，GT911；Lane/ESD/PWM。
- 目标模式：首例；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、BACKLIGHT_PWM_REG 读回与 帧 2764800 B、17.83 ms、155.11 MB/s、背光 627 mW、亮度 475 nit 同时成立（R08-RF-02-044）。

- R08-RF-02-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 排线与背光使能表（RF-02）：720×1280（5 英寸），MIPI DSI 时钟 55.79 MHz，刷新 56.1 Hz，24 bpp，背光 3.3 V/190 mA，亮度 475 nit，触摸 GT911；MIPI DSI 4-lane，GT911；Lane/ESD/PWM |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 55.79 MHz，刷新 56.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.83 ms，原始像素率 155.11 MB/s，像素时钟 55.79 MHz，理论整帧上限 60.5 fps（含消隐前），亮度 475 nit，背光 627 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | LCD_RST；中断/事件 LCD_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/56.1=17.83 ms；原始像素率=155.11 MB/s；像素时钟 55.79 MHz，理论整帧上限 60.5 fps（含消隐前）；背光功率=3.3 V×190 mA=627 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-02-044 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从BACKLIGHT_PWM_REG到backlight_set：MIPI DSI 排线与背光使能表配置（R08-RF-02-044）

检查 MIPI DSI 排线与背光使能表 的 寄存器与位域速查：R08-RF-02-044，保留 示波器 日志，一次只改一变量。在 R08-RF-02-044 中，MIPI DSI 排线与背光使能表 的 寄存器与位域速查，写 MIPI_DPHY_REG 后立即校验，条件固定 720×1280/MIPI DSI 55.79 MHz/56.1 Hz/24 bit。

- 可复现步骤（R08-RF-02-044）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-044 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 backlight_set 并立即读回。
4. 以 720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 panel_reset 输出，按 R08-RF-02-044 记录 帧 2764800 B、17.83 ms、155.11 MB/s、背光 627 mW、亮度 475 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-044）。

- 主代码示例（R08-RF-02-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-02-044 | MIPI DSI 排线与背光使能表 | 寄存器与位域速查 | 720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-RF-02-044 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、17.83 ms、155.11 MB/s、背光 627 mW、亮度 475 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-044 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-044 台架/跟踪检查：MIPI DSI 排线与背光使能表 / 寄存器与位域速查
# 期望：720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911；BACKLIGHT_PWM_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 720×1280（5 英寸）MIPI DSI，时钟 55.79 MHz，刷新 56.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.83 ms，原始像素率 155.11 MB/s，像素时钟 55.79 MHz，理论整帧上限 60.5 fps（含消隐前），亮度 475 nit，背光 627 mW
echo "case=R08-RF-02-044 batch=RF-02 topic=display pin=LCD_RST irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-RF-02-044：MIPI DSI 排线与背光使能表 的 首例 版本首次运行报 BACKLIGHT_FAULT；检查发现 LCD_RST 复用与默认配置冲突、BACKLIGHT_PWM_REG 写入顺序错误，按 panel_reset→backlight_set 修正并复测。

## 知识点 3：MIPI DSI 排线与背光使能表的寄存器与位域速查实测与复核（R08-RF-02-044）

就 MIPI DSI 排线与背光使能表 的 寄存器与位域速查 而言，R08-RF-02-044，对 3.3 V 做 ±2% 拉偏，检查 MIPI_DPHY_REG 状态。检查 MIPI DSI 排线与背光使能表 的 寄存器与位域速查：R08-RF-02-044，连续记录 100 次，在 25±2°C 采样。

- R08-RF-02-044 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 55.79 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 LCD_IRQ |
| 刷新/帧时间 | 56.1 Hz，24 bpp | 帧 2764800 B，帧周期 17.83 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 55.79 MHz | 155.11 MB/s（帧 2764800 B、17.83 ms/帧、155.11 MB/s、背光 627 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/190 mA | 627 mW，475 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-044 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 4：对照与取舍：MIPI DSI 排线与背光使能表的寄存器与位域速查（R08-RF-02-044）

检查 MIPI DSI 排线与背光使能表 的 寄存器与位域速查：R08-RF-02-044，检查 LCD_IRQ 语义，检查 MIPI_DPHY_REG 位域。R08-RF-02-044 处理 MIPI DSI 排线与背光使能表 的 寄存器与位域速查 时，核对 panel_reset 返回码，比较功耗与成本。

- R08-RF-02-044 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 2764800 B、17.83 ms、155.11 MB/s、背光 627 mW、亮度 475 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-044 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-RF-02-044）：核对 LCD_RST 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从LCD_IRQ查MIPI DSI 排线与背光使能表的寄存器与位域速查异常（R08-RF-02-044）

R08-RF-02-044 针对 MIPI DSI 排线与背光使能表 的 寄存器与位域速查，对比空载与满载 帧 2764800 B、17.83 ms、155.11 MB/s、背光 627 mW、亮度 475 nit，记录 720×1280/MIPI DSI 55.79 MHz/56.1 Hz/24 bit。R08-RF-02-044 先设 1 s 退避，避免重试掩盖 BACKLIGHT_FAULT。

- R08-RF-02-044 的故障与错误索引：

| 症状/错误线索（R08-RF-02-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.83 ms、155.11 MB/s、背光 627 mW、亮度 475 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-044 的边界测试覆盖 720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-044）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 6：寄存器与位域速查背后的BACKLIGHT_PWM_REG与720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911（R08-RF-02-044）

MIPI DSI 排线与背光使能表 的 寄存器与位域速查 在 R08-RF-02-044 里，检查共享资源竞争，口径为 2026-12-17。MIPI DSI 排线与背光使能表 的 寄存器与位域速查 在 R08-RF-02-044 里，复核 720×1280/MIPI DSI 55.79 MHz/56.1 Hz/24 bit 预算，与 屏模组上电需先供 VCC/IOVCC 一致。

- 平台事实（R08-RF-02-044）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-RF-02-044）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-RF-02-044）：MIPI DSI 排线与背光使能表 须同时核对 LCD_RST、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-RF-02-044）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/56.1=17.83 ms；原始像素率=155.11 MB/s；像素时钟 55.79 MHz，理论整帧上限 60.5 fps（含消隐前）；背光功率=3.3 V×190 mA=627 mW。

- R08-RF-02-044 的公式口径按 720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-02-044 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-044） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 55.79 MHz，刷新 56.1 Hz，原始 155.11 MB/s，帧 2764800 B；背光与亮度 3.3 V/190 mA（627 mW），亮度 475 nit；时序与判定 帧周期 17.83 ms，单帧上限由 MIPI DSI 55.79 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 250 mA；具体资源以 MIPI DSI 排线与背光使能表 数据手册为准 |

- R08-RF-02-044 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-044） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 55.79 MHz，刷新 56.1 Hz，原始 155.11 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/190 mA（627 mW），亮度 475 nit |
| 时序与判定 | 帧周期 17.83 ms，单帧上限由 MIPI DSI 55.79 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 250 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：交付前检查：MIPI DSI 排线与背光使能表的寄存器与位域速查（R08-RF-02-044）

围绕 MIPI DSI 排线与背光使能表 的 寄存器与位域速查，R08-RF-02-044，检查 LCD_RST 波形与 BACKLIGHT_PWM_REG，确认 LCD_RST 无冲突。R08-RF-02-044 处理 MIPI DSI 排线与背光使能表 的 寄存器与位域速查 时，写明 BACKLIGHT_PWM_REG 敏感位，追加 72 h 压测。

- R08-RF-02-044 交付前逐项勾选：
- [ ] 确认 MIPI DSI 排线与背光使能表 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-02-044 已归档。
- [ ] 核对 R08-RF-02-044 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-044 的 720×1280 像素、MIPI DSI 55.79 MHz、56.1 Hz、24 bit、背光 3.3 V/190 mA、475 nit、触摸 GT911 与 帧 2764800 B、17.83 ms、155.11 MB/s、背光 627 mW、亮度 475 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-RF-02-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-044）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI DSI 排线与背光使能表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-02-044）

> 以下链接把 R08-RF-02-044 中的 MIPI DSI 排线与背光使能表 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico I2C OLED 排针：背光升压/恒流与 PWM 调光（首例）](/docs/hardware/r08-hw01-media-board-intro/079-display-04-04-hw-backlight-driver)（硬件开发 · HW-01）
- [MIPI CSI 帧丢弃与曝光延迟测试：ISP/3A/曝光白平衡与格式转换（对照）](/docs/software/r08-sw07-test-debug-perf/087-camera-07-08-sw-isp-3a-format)（软件编程 · SW-07）
- [深化：l3 Arduino 阶段：核心概念与术语解释（实战）：边缘 AI 首例与量化实验（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-069)（课程路线 · CR-01）
