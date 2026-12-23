---
category: hardware
description: LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- platform/hwdisp
- new
title: LVDS 7.0 英寸 1024×600 屏：RGB 并口与 MIPI DSI/LVDS/eDP（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# LVDS 7.0 英寸 1024×600 屏：RGB 并口与 MIPI DSI/LVDS/eDP（故障）

> 记录：HW-02 的 LVDS 7.0 英寸 1024×600 屏在 RGB 并口与 MIPI DSI/LVDS/eDP 上围绕显示与图形接口展开，公式、代码、复核表与故障树同页可查。

 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；故障；LVDS 7.0 英寸 1024×600 屏；MIPI_DPHY_REG；LCD_CTRL_REG；display_board_init；panel_reset；BL_PWM；TOUCH_IRQ；TOUCH_NO_ACK；c1313ccda443；校验 bcac663ba27ff58b70e16796；指纹 6957bb4bb17edd140dea68d8。0xbcac663ba27ff58b70e16796 0x6957bb4bb17edd140dea68d8 0xc1313ccda443 0xbcac663ba27fc1313c。

## 知识点 1：边界先行：LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP

记录显示 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP，区分手册值与台架值，判据是帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit。按的复核，LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP，读回 LCD_CTRL_REG 状态，并记录 TOUCH_NO_ACK。

- 记录号：；对象：LVDS 7.0 英寸 1024×600 屏（HW-02 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 49.25 MHz，刷新 61.4 Hz，24 bpp，背光 5 V/289 mA，亮度 523 nit，触摸 GT911；LVDS 4-lane，GT911。
- 目标模式：故障；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、MIPI_DPHY_REG 读回与帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LVDS 7.0 英寸 1024×600 屏（HW-02）：1024×600（7 英寸），LVDS 时钟 49.25 MHz，刷新 61.4 Hz，24 bpp，背光 5 V/289 mA，亮度 523 nit，触摸 GT911；LVDS 4-lane，GT911 |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 49.25 MHz，刷新 61.4 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.29 ms，原始像素率 113.17 MB/s，像素时钟 49.25 MHz，理论整帧上限 80.2 fps（含消隐前），亮度 523 nit，背光 1445 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 display_board_init / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/61.4=16.29 ms；原始像素率=113.17 MB/s；像素时钟 49.25 MHz，理论整帧上限 80.2 fps（含消隐前）；背光功率=5 V×289 mA=1445 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP

就 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，评估替代料与供货，对照 panel_reset 能力。LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP 在里，保留板级适配层，记录 BACKLIGHT_FAULT 处理。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核验证帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911 回归 display_board_init 与 TOUCH_NO_ACK。

- 兼容提醒：核对 BL_PWM 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP归档与下一步

 处理 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP 时，写明 MIPI_DPHY_REG 敏感位，追加 72 h 压测。在中，LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 BL_PWM 波形与 MIPI_DPHY_REG，记录帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit 达标。

- 交付前逐项勾选：
- [ ] 确认 LVDS 7.0 英寸 1024×600 屏型号/修订版、显示硬件与屏模组板级设计工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 display_board_init 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911 与帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit。
- [ ] 完成故障边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 LVDS 7.0 英寸 1024×600 屏的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：LVDS 7.0 英寸 1024×600 屏常见失败模式与BACKLIGHT_FAULT

检查 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP：，先查 TOUCH_NO_ACK 与 BACKLIGHT_FAULT，补测 BACKLIGHT_FAULT 回归。检查 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP：，回溯 TOUCH_IRQ 抢占，确认 5.0 V 稳定。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 display_board_init 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- 的边界测试覆盖 1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 5：可复现步骤：LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP

对 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 TOUCH_NO_ACK 返回分支，保存示波器输出。检查 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP：，先调用 display_board_init 初始化，对照帧 1843200 B、16.29 ms/帧、113.17 MB/s、背光 1445 mW。

- 可复现步骤：
1. 确认显示硬件与屏模组板级设计工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按记录帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | LVDS 7.0 英寸 1024×600 屏 | RGB 并口与 MIPI DSI/LVDS/eDP | 1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 1843200
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf(" value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit */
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
#  台架/跟踪检查：LVDS 7.0 英寸 1024×600 屏 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911；MIPI_DPHY_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 1024×600（7 英寸）LVDS，时钟 49.25 MHz，刷新 61.4 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.29 ms，原始像素率 113.17 MB/s，像素时钟 49.25 MHz，理论整帧上限 80.2 fps（含消隐前），亮度 523 nit，背光 1445 mW
echo "case= batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例：故障验证中 LVDS 7.0 英寸 1024×600 屏触发“TOUCH_NO_ACK”；现场先量 5.0 V 与 BL_PWM，再用示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核观察 TOUCH_IRQ 与日志，读回 MIPI_DPHY_REG 发现配置位未生效，修正后恢复 1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911。

## 知识点 6：从MIPI_DPHY_REG看LVDS 7.0 英寸 1024×600 屏的RGB 并口与 MIPI DSI/LVDS/eDP

在中，LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP，复核 1024×600/LVDS 49.25 MHz/61.4 Hz/24 bit 预算，按 datasheet 记录。就 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，画 display_board_init→panel_reset 时序，由帧 1843200 B、16.29 ms/帧、113.17 MB/s、背光 1445 mW 约束。

- 平台事实：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口：LVDS 7.0 英寸 1024×600 屏须同时核对 BL_PWM、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/61.4=16.29 ms；原始像素率=113.17 MB/s；像素时钟 49.25 MHz，理论整帧上限 80.2 fps（含消隐前）；背光功率=5 V×289 mA=1445 mW。

- 的公式口径按 1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。|
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 49.25 MHz，刷新 61.4 Hz，原始 113.17 MB/s，帧 1843200 B；背光与亮度 5 V/289 mA（1445 mW），亮度 523 nit；时序与判定帧周期 16.29 ms，单帧上限由 LVDS 49.25 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 349 mA；具体资源以 LVDS 7.0 英寸 1024×600 屏数据手册为准 |

- 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 49.25 MHz，刷新 61.4 Hz，原始 113.17 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/289 mA（1445 mW），亮度 523 nit |
| 时序与判定 | 帧周期 16.29 ms，单帧上限由 LVDS 49.25 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 349 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：测量记录：RGB 并口与 MIPI DSI/LVDS/eDP在LVDS 7.0 英寸 1024×600 屏上的表现

围绕 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP，用示波器采样帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit，查 TOUCH_NO_ACK 次数。对 LVDS 7.0 英寸 1024×600 屏的 RGB 并口与 MIPI DSI/LVDS/eDP，导出帧 1843200 B、16.29 ms、113.17 MB/s、背光 1445 mW、亮度 523 nit 数据，口径标 datasheet。

- 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 49.25 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 61.4 Hz，24 bpp | 帧 1843200 B，帧周期 16.29 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 49.25 MHz | 113.17 MB/s（帧 1843200 B、16.29 ms/帧、113.17 MB/s、背光 1445 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/289 mA | 1445 mW，523 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 1024×600 像素、LVDS 49.25 MHz、61.4 Hz、24 bit、背光 5 V/289 mA、523 nit、触摸 GT911 条件下用示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 交叉链接

> 以下链接把中的 LVDS 7.0 英寸 1024×600 屏与 RGB 并口与 MIPI DSI/LVDS/eDP 放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [帧同步与转义：工程化与CI流水线（复盘）：上位机/Qt/Web 预览与日志](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-003)（软件编程 · SW-09）
- [实战路线·麦克风录音削波与噪声：验收标准与自测清单（双缓冲）](/docs/course/r08-cr09-project-fault-route/018-audio-05-13-course-acceptance-check)（课程路线 · CR-09）
- [STM32F2 系列：生态库与例程（排错）：性能基线与实测（驱动）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-031)（芯片专栏 · CH-01）

---

**上一篇**：[2.13 英寸 250×122 电子纸：RGB 并口与 MIPI DSI/LVDS/eDP（驱动](./031-display-15-03-hw-parallel-mipi-lvds.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[eDP 11.6 英寸 1920×1080 屏：图像/音频/帧率/延迟质量测量（双缓冲）](./033-display-11-16-hw-quality-measurement.md)
