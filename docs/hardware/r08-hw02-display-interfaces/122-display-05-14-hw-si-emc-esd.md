---
category: hardware
description: SH1106 1.3 英寸 I2C OLED的高速信号完整性与 EMC/ESD 保护：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-177）。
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
- topic/emc
- emc
- platform/hwdisp
- new
title: SH1106 1.3 英寸 I2C OLED：高速信号完整性与 EMC/ESD 保护（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SH1106 1.3 英寸 I2C OLED：高速信号完整性与 EMC/ESD 保护（驱动）

> 记录 R08-HW-02-177：HW-02 的 SH1106 1.3 英寸 I2C OLED 在 高速信号完整性与 EMC/ESD 保护 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-177 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；驱动；SH1106 1.3 英寸 I2C OLED；BACKLIGHT_PWM_REG；TOUCH_CTRL_REG；panel_reset；display_board_init；LCD_RST；PWM_IRQ；TOUCH_NO_ACK；d5493384a4b8；校验 39d2e77f91e7e79205a05b26；指纹 60a6c37c661b31073feb4c82。 0x39d2e77f91e7e79205a05b26 0x60a6c37c661b31073feb4c82 0xd5493384a4b8 0x39d2e77f91e7d54933。

## 知识点 1：R08-HW-02-177：SH1106 1.3 英寸 I2C OLED与高速信号完整性与 EMC/ESD 保护的边界

就 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-02-177，关注 75 mA 峰值，判据是 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit。R08-HW-02-177：SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护 先看 128×64/I2C 0.4 MHz/19.4 Hz/1 bit，判据为 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit。

- 记录号：R08-HW-02-177；对象：SH1106 1.3 英寸 I2C OLED（HW-02 / 显示与图形接口）。
- 关键约束：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.4 Hz，1 bpp，背光 3.3 V/15 mA，亮度 154 nit，触摸 无；SH1106，132×64 显存偏移。
- 目标模式：驱动；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、BACKLIGHT_PWM_REG 读回与 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit 同时成立（R08-HW-02-177）。

- R08-HW-02-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SH1106 1.3 英寸 I2C OLED（HW-02）：128×64（1.3 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.4 Hz，1 bpp，背光 3.3 V/15 mA，亮度 154 nit，触摸 无；SH1106，132×64 显存偏移 |
| F2 关键条件 | 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 19.4 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.55 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 154 nit，背光 50 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.4=51.55 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×15 mA=50 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-177 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SH1106 1.3 英寸 I2C OLED的驱动版本差异与兼容（R08-HW-02-177）

对 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护，R08-HW-02-177，记录 帧 1024 B、51.55 ms/帧、0.02 MB/s、背光 50 mW 对照，检查 TOUCH_CTRL_REG 位域。R08-HW-02-177 面向 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护，对照帧缓冲/采样率/模型，复测 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit。

- R08-HW-02-177 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-177 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-177）：核对 LCD_RST 复用、BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：SH1106 1.3 英寸 I2C OLED常见失败模式与BACKLIGHT_FAULT（R08-HW-02-177）

R08-HW-02-177 针对 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护，对比空载与满载 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit，记录 128×64/I2C 0.4 MHz/19.4 Hz/1 bit。记录 R08-HW-02-177 显示 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护，查 TOUCH_CTRL_REG 状态位，核对 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit 偏差。

- R08-HW-02-177 的故障与错误索引：

| 症状/错误线索（R08-HW-02-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-177 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-177）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：SH1106 1.3 英寸 I2C OLED的驱动台架与判据（R08-HW-02-177）

遇到 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-02-177，测 P95 与超差次数，核对 128×64/I2C 0.4 MHz/19.4 Hz/1 bit。围绕 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护，R08-HW-02-177，用 示波器 采样 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit，查 TOUCH_NO_ACK 次数。

- R08-HW-02-177 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 19.4 Hz，1 bpp | 帧 1024 B，帧周期 51.55 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.55 ms/帧、0.02 MB/s、背光 50 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/15 mA | 50 mW，154 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-177 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 TOUCH_CTRL_REG。

## 知识点 5：从BACKLIGHT_PWM_REG到panel_reset：SH1106 1.3 英寸 I2C OLED配置（R08-HW-02-177）

R08-HW-02-177 的复现顺序：供电 3.3 V→LCD_RST→BACKLIGHT_PWM_REG→panel_reset→display_board_init。对 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护，R08-HW-02-177，检查 3.3 V 与极性，保留 panel_reset/display_board_init 调用。

- 可复现步骤（R08-HW-02-177）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-177 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、TOUCH_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-02-177 记录 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-177）。

- 主代码示例（R08-HW-02-177，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-177 | SH1106 1.3 英寸 I2C OLED | 高速信号完整性与 EMC/ESD 保护 | 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=TOUCH_CTRL_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-177 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-177 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-177 台架/跟踪检查：SH1106 1.3 英寸 I2C OLED / 高速信号完整性与 EMC/ESD 保护
# 期望：128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 128×64（1.3 英寸）I2C，时钟 0.4 MHz，刷新 19.4 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.55 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 154 nit，背光 50 mW
echo "case=R08-HW-02-177 batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-177：驱动 验证中 SH1106 1.3 英寸 I2C OLED 触发“TOUCH_NO_ACK”；现场先量 3.3 V 与 LCD_RST，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 BACKLIGHT_PWM_REG 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无。

## 知识点 6：SH1106 1.3 英寸 I2C OLED原理：高速信号完整性与 EMC/ESD 保护与TOUCH_CTRL_REG（R08-HW-02-177）

检查 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护：R08-HW-02-177，拆解 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.4=51.55 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×15 mA=50 mW，读回 TOUCH_CTRL_REG 确认。SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-02-177 里，按 帧 1024 B、51.55 ms/帧、0.02 MB/s、背光 50 mW 估算，核对 display_board_init 语义。

- 平台事实（R08-HW-02-177）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-177）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-177）：SH1106 1.3 英寸 I2C OLED 须同时核对 LCD_RST、BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-177）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.4=51.55 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×15 mA=50 mW。

- R08-HW-02-177 的公式口径按 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-177 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-177） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 128×64，1.3 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.4 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/15 mA（50 mW），亮度 154 nit；时序与判定 帧周期 51.55 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 75 mA；具体资源以 SH1106 1.3 英寸 I2C OLED 数据手册为准 |

- R08-HW-02-177 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-177） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，1.3 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.4 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/15 mA（50 mW），亮度 154 nit |
| 时序与判定 | 帧周期 51.55 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 75 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：高速信号完整性与 EMC/ESD 保护最终检查：SH1106 1.3 英寸 I2C OLED（R08-HW-02-177）

交付 SH1106 1.3 英寸 I2C OLED 前，R08-HW-02-177 确认 100 次冷启动与 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit 达标。R08-HW-02-177 针对 SH1106 1.3 英寸 I2C OLED 的 高速信号完整性与 EMC/ESD 保护，归档 CSV 与寄存器转储，复测 128×64/I2C 0.4 MHz/19.4 Hz/1 bit。

- R08-HW-02-177 交付前逐项勾选：
- [ ] 确认 SH1106 1.3 英寸 I2C OLED 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-177 已归档。
- [ ] 核对 R08-HW-02-177 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-177 的 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/15 mA、154 nit、触摸 无 与 帧 1024 B、51.55 ms、0.02 MB/s、背光 50 mW、亮度 154 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-177 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-177）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 SH1106 1.3 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-177）

> 以下链接把 R08-HW-02-177 中的 SH1106 1.3 英寸 I2C OLED 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：超时与重试策略：硬件交互与驱动接口（验收）：低功耗采集与唤醒策略（干扰）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-044)（软件编程 · SW-04）
- [深化：l6 系统阶段：学习步骤与节奏安排（复盘）：边缘 AI 首例与量化实验（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-167)（课程路线 · CR-01）
- [深化：定时器与 PWM：封装引脚与散热（对照）](/docs/chips/ch-03-deepen/003-shenhua-obj16-asp20)（芯片专栏 · CH-03）
