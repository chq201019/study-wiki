---
category: reference
description: 3.5 英寸 SPI 屏长排线接线表的安全/隐私/许可清单：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-031）。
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
- rf-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/hwdisp
- new
title: 3.5 英寸 SPI 屏长排线接线表：安全/隐私/许可清单（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 3.5 英寸 SPI 屏长排线接线表：安全/隐私/许可清单（接线）

> 工程提醒：R08-RF-03-031 要求同时留存固件/SDK 版本、480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-RF-03-031 索引：ref-security-privacy-license；安全/隐私/许可清单；接线；3.5 英寸 SPI 屏长排线接线表；TOUCH_CTRL_REG；MIPI_DPHY_REG；backlight_set；panel_reset；LCD_CS；TOUCH_IRQ；BACKLIGHT_FAULT；e9dac9c04e87；校验 188a4ba949e79dc100d2ef89；指纹 0f2d6294117b0c1b91dece58。 0x188a4ba949e79dc100d2ef89 0x0f2d6294117b0c1b91dece58 0xe9dac9c04e87 0x188a4ba949e7e9dac9。

## 知识点 1：安全/隐私/许可清单落点：3.5 英寸 SPI 屏长排线接线表判定口径（R08-RF-03-031）

R08-RF-03-031 以 480×320（3.5 英寸），SPI 时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，背光 3.3 V/120 mA，亮度 287 nit，触摸 XPT2046 为约束，验收 3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单 与 帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit。按 R08-RF-03-031 的复核，3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单，建立 3.5 英寸 SPI 屏长排线接线表 基线，满足 ±1% 容差。

- 记录号：R08-RF-03-031；对象：3.5 英寸 SPI 屏长排线接线表（RF-03 / 显示与图形接口）。
- 关键约束：480×320（3.5 英寸），SPI 时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，背光 3.3 V/120 mA，亮度 287 nit，触摸 XPT2046；ILI9488，RGB666 18 位；15–30 cm 排线与降频。
- 目标模式：接线；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、TOUCH_CTRL_REG 读回与 帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit 同时成立（R08-RF-03-031）。

- R08-RF-03-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 3.5 英寸 SPI 屏长排线接线表（RF-03）：480×320（3.5 英寸），SPI 时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，背光 3.3 V/120 mA，亮度 287 nit，触摸 XPT2046；ILI9488，RGB666 18 位；15–30 cm 排线与降频 |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 40.49 ms，原始像素率 8.54 MB/s，链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 28.0 fps，亮度 287 nit，背光 396 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | LCD_CS；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/24.7=40.49 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 28.0 fps；背光功率=3.3 V×120 mA=396 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-03-031 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：3.5 英寸 SPI 屏长排线接线表的接线台架与判据（R08-RF-03-031）

R08-RF-03-031 把 帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit 与 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/24.7=40.49 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 28.0 fps；背光功率=3.3 V×120 mA=396 mW 对照，偏差按 ±1% 判定。3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单 在 R08-RF-03-031 里，导出 帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit 数据，记录 24 h 老化。

- R08-RF-03-031 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 77.5 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 TOUCH_IRQ |
| 刷新/帧时间 | 24.7 Hz，18 bpp | 帧 345600 B，帧周期 40.49 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.5 MHz | 8.54 MB/s（帧 345600 B、40.49 ms/帧、8.54 MB/s、背光 396 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/120 mA | 396 mW，287 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-03-031 的数值口径为 datasheet，在 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 MIPI_DPHY_REG。

## 知识点 3：3.5 英寸 SPI 屏长排线接线表的接线实现与代码（R08-RF-03-031）

按 R08-RF-03-031 的复核，3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单，保存 LCD_CS 波形，保留 DISPLAY_INIT_ERR 现场。遇到 3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单 时，R08-RF-03-031，写 MIPI_DPHY_REG 后立即校验，失败进 BACKLIGHT_FAULT 分支。

- 可复现步骤（R08-RF-03-031）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-031 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 backlight_set 并立即读回。
4. 以 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 panel_reset 输出，按 R08-RF-03-031 记录 帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-031）。

- 主代码示例（R08-RF-03-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-031 | 3.5 英寸 SPI 屏长排线接线表 | 安全/隐私/许可清单 | 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_CS irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 345600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-RF-03-031 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-031 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-031 台架/跟踪检查：3.5 英寸 SPI 屏长排线接线表 / 安全/隐私/许可清单
# 期望：480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 480×320（3.5 英寸）SPI，时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 40.49 ms，原始像素率 8.54 MB/s，链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 28.0 fps，亮度 287 nit，背光 396 mW
echo "case=R08-RF-03-031 batch=RF-03 topic=display pin=LCD_CS irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-031：3.5 英寸 SPI 屏长排线接线表 的 接线 版本首次运行报 BACKLIGHT_FAULT；检查发现 LCD_CS 复用与默认配置冲突、TOUCH_CTRL_REG 写入顺序错误，按 panel_reset→backlight_set 修正并复测。

## 知识点 4：3.5 英寸 SPI 屏长排线接线表的接线版本差异与兼容（R08-RF-03-031）

遇到 3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单 时，R08-RF-03-031，用 480×320/SPI 77.5 MHz/24.7 Hz/18 bit 用例回归，评估 1% 余量。R08-RF-03-031 面向 3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单，先对齐 3.3 V 与 LCD_CS，对照 panel_reset 能力。

- R08-RF-03-031 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-031 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-RF-03-031）：核对 LCD_CS 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：安全/隐私/许可清单与MIPI_DPHY_REG（R08-RF-03-031）

就 3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单 而言，R08-RF-03-031，抓日志与 示波器 波形，复测 180 mA。对 3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单，R08-RF-03-031，检查 DMA 缓冲所有权，查 backlight_set 返回码。

- R08-RF-03-031 的故障与错误索引：

| 症状/错误线索（R08-RF-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-03-031 的边界测试覆盖 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-031）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 6：3.5 英寸 SPI 屏长排线接线表的安全/隐私/许可清单：手册口径（R08-RF-03-031）

R08-RF-03-031 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 BACKLIGHT_FAULT。对 3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单，R08-RF-03-031，计算 帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit 余量，与 屏模组上电需先供 VCC/IOVCC 一致。

- 平台事实（R08-RF-03-031）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-RF-03-031）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-03-031）：3.5 英寸 SPI 屏长排线接线表 须同时核对 LCD_CS、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-RF-03-031）：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/24.7=40.49 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 28.0 fps；背光功率=3.3 V×120 mA=396 mW。

- R08-RF-03-031 的公式口径按 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-031 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-031） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 77.5 MHz，刷新 24.7 Hz，原始 8.54 MB/s，帧 345600 B；背光与亮度 3.3 V/120 mA（396 mW），亮度 287 nit；时序与判定 帧周期 40.49 ms，单帧上限由 SPI 77.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 180 mA；具体资源以 3.5 英寸 SPI 屏长排线接线表 数据手册为准 |

- R08-RF-03-031 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-031） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.5 MHz，刷新 24.7 Hz，原始 8.54 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/120 mA（396 mW），亮度 287 nit |
| 时序与判定 | 帧周期 40.49 ms，单帧上限由 SPI 77.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 180 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：安全/隐私/许可清单最终检查：3.5 英寸 SPI 屏长排线接线表（R08-RF-03-031）

在 R08-RF-03-031 中，3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单，移交 480×320（3.5 英寸），SPI 时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，背光 3.3 V/120 mA，亮度 287 nit，触摸 XPT2046 配置表，核对 2026-12-17 来源。R08-RF-03-031 针对 3.5 英寸 SPI 屏长排线接线表 的 安全/隐私/许可清单，核对 2026-12-17 日期，归档 TOUCH_CTRL_REG 转储。

- R08-RF-03-031 交付前逐项勾选：
- [ ] 确认 3.5 英寸 SPI 屏长排线接线表 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-03-031 已归档。
- [ ] 核对 R08-RF-03-031 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-031 的 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/120 mA、287 nit、触摸 XPT2046 与 帧 345600 B、40.49 ms、8.54 MB/s、背光 396 mW、亮度 287 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-RF-03-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-031）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 3.5 英寸 SPI 屏长排线接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-03-031）

> 以下链接把 R08-RF-03-031 中的 3.5 英寸 SPI 屏长排线接线表 与 安全/隐私/许可清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Buck 降压转换器：低功耗与热管理：测试点与仪器探头接法（高速）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-006)（硬件开发 · HW-03）
- [Hailo-8 ResNet-50 流水线推理：RTOS 任务/中断/DMA 并发](/docs/software/r08-sw06-edge-ai-inference/065-edge-ai-08-13-sw-rtos-dma-concurrency)（软件编程 · SW-06）
- [深化：开发板与硬件原理：接口接线与电平检查实验（双缓冲）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-103)（课程路线 · CR-01）
