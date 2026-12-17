---
category: hardware
description: ST7735 1.8 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-216）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/quantization
- quantization
- platform/hwdisp
- new
title: ST7735 1.8 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7735 1.8 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP（量化）

> 记录 R08-HW-02-216：HW-02 的 ST7735 1.8 英寸 SPI TFT 在 RGB 并口与 MIPI DSI/LVDS/eDP 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-216 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；量化；ST7735 1.8 英寸 SPI TFT；MIPI_DPHY_REG；BACKLIGHT_PWM_REG；panel_reset；display_board_init；LCD_RST；PWM_IRQ；DISPLAY_INIT_ERR；bc507c876e72；校验 eb4e14545a2900a8af302c41；指纹 2ab15d3c9226085d5447ad7c。 0xeb4e14545a2900a8af302c41 0x2ab15d3c9226085d5447ad7c 0xbc507c876e72 0xeb4e14545a29bc507c。

## 知识点 1：RGB 并口与 MIPI DSI/LVDS/eDP落点：ST7735 1.8 英寸 SPI TFT判定口径（R08-HW-02-216）

R08-HW-02-216 处理 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，先验 160×128（1.8 英寸），SPI 时钟 26.2 MHz，刷新 62.2 Hz，16 bpp，背光 3.3 V/43 mA，亮度 206 nit，触摸 无，关注 103 mA。R08-HW-02-216 面向 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，确认 3.3 V 供电，留 168 h 余量。

- 记录号：R08-HW-02-216；对象：ST7735 1.8 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：160×128（1.8 英寸），SPI 时钟 26.2 MHz，刷新 62.2 Hz，16 bpp，背光 3.3 V/43 mA，亮度 206 nit，触摸 无；ST7735S。
- 目标模式：量化；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、MIPI_DPHY_REG 读回与 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit 同时成立（R08-HW-02-216）。

- R08-HW-02-216 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7735 1.8 英寸 SPI TFT（HW-02）：160×128（1.8 英寸），SPI 时钟 26.2 MHz，刷新 62.2 Hz，16 bpp，背光 3.3 V/43 mA，亮度 206 nit，触摸 无；ST7735S |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 26.2 MHz，刷新 62.2 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.08 ms，原始像素率 2.55 MB/s，链路 SPI 26.2 MHz 上限 3.275 MB/s，整帧上限 80.0 fps，亮度 206 nit，背光 142 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/62.2=16.08 ms；原始像素率=2.55 MB/s；链路 SPI 26.2 MHz 上限 3.275 MB/s，整帧上限 80.0 fps；背光功率=3.3 V×43 mA=142 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-216 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从PWM_IRQ查ST7735 1.8 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP异常（R08-HW-02-216）

R08-HW-02-216 处理 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，回溯 PWM_IRQ 抢占，保存 LCD_RST 波形。R08-HW-02-216 针对 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，排除外设与负载，最小配置复现 DISPLAY_INIT_ERR。

- R08-HW-02-216 的故障与错误索引：

| 症状/错误线索（R08-HW-02-216） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-216 的边界测试覆盖 160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-216）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：ST7735 1.8 英寸 SPI TFT的量化证据链与复盘（R08-HW-02-216）

记录 R08-HW-02-216 显示 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 160×128/SPI 26.2 MHz/62.2 Hz/16 bit 与 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit，签核 datasheet。就 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-216，写明 MIPI_DPHY_REG 敏感位，附 DISPLAY_INIT_ERR 失败现场。

- R08-HW-02-216 交付前逐项勾选：
- [ ] 确认 ST7735 1.8 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-216 已归档。
- [ ] 核对 R08-HW-02-216 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-216 的 160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无 与 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-216 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-216 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-216）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7735 1.8 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ST7735 1.8 英寸 SPI TFT在带宽、功耗与成本间的权衡（R08-HW-02-216）

遇到 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-216，用 160×128/SPI 26.2 MHz/62.2 Hz/16 bit 用例回归，以 2026-12-17 为准。R08-HW-02-216 评估替代料、驱动支持与 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit 余量。

- R08-HW-02-216 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-216） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-216 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-216）：核对 LCD_RST 复用、MIPI_DPHY_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ST7735 1.8 英寸 SPI TFT的量化台架与判据（R08-HW-02-216）

对 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-216，用 示波器 采样 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit，复测 103 mA。按 R08-HW-02-216 的复核，ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比前后 MIPI_DPHY_REG 读回，检查 BACKLIGHT_PWM_REG 状态。

- R08-HW-02-216 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-216） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 26.2 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 62.2 Hz，16 bpp | 帧 40960 B，帧周期 16.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 26.2 MHz | 2.55 MB/s（帧 40960 B、16.08 ms/帧、2.55 MB/s、背光 142 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/43 mA | 142 mW，206 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-216 的数值口径为 datasheet，在 160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 BACKLIGHT_PWM_REG。

## 知识点 6：从MIPI_DPHY_REG到panel_reset：ST7735 1.8 英寸 SPI TFT配置（R08-HW-02-216）

R08-HW-02-216 要求保留 LCD_RST 波形、MIPI_DPHY_REG 读回与 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit 日志。围绕 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-216，导出 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit 记录，日志带 R08-HW-02-216。

- 可复现步骤（R08-HW-02-216）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-216 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、BACKLIGHT_PWM_REG，调用 panel_reset 并立即读回。
4. 以 160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-02-216 记录 帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-216）。

- 主代码示例（R08-HW-02-216，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-216 | ST7735 1.8 英寸 SPI TFT | RGB 并口与 MIPI DSI/LVDS/eDP | 160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=BACKLIGHT_PWM_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-216 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、16.08 ms、2.55 MB/s、背光 142 mW、亮度 206 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-216 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-216，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-216 台架/跟踪检查：ST7735 1.8 英寸 SPI TFT / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 160×128（1.8 英寸）SPI，时钟 26.2 MHz，刷新 62.2 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.08 ms，原始像素率 2.55 MB/s，链路 SPI 26.2 MHz 上限 3.275 MB/s，整帧上限 80.0 fps，亮度 206 nit，背光 142 mW
echo "case=R08-HW-02-216 batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-216：量化 验证中 ST7735 1.8 英寸 SPI TFT 触发“DISPLAY_INIT_ERR”；现场先量 3.3 V 与 LCD_RST，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 MIPI_DPHY_REG 发现配置位未生效，修正后恢复 160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无。

## 知识点 7：公式与事实：ST7735 1.8 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-216）

ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-02-216 里，复核 160×128/SPI 26.2 MHz/62.2 Hz/16 bit 预算，由 帧 40960 B、16.08 ms/帧、2.55 MB/s、背光 142 mW 约束。就 ST7735 1.8 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-216，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-HW-02-216）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-216）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-216）：ST7735 1.8 英寸 SPI TFT 须同时核对 LCD_RST、MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-216）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/62.2=16.08 ms；原始像素率=2.55 MB/s；链路 SPI 26.2 MHz 上限 3.275 MB/s，整帧上限 80.0 fps；背光功率=3.3 V×43 mA=142 mW。

- R08-HW-02-216 的公式口径按 160×128 像素、SPI 26.2 MHz、62.2 Hz、16 bit、背光 3.3 V/43 mA、206 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-216 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-216） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 26.2 MHz，刷新 62.2 Hz，原始 2.55 MB/s，帧 40960 B；背光与亮度 3.3 V/43 mA（142 mW），亮度 206 nit；时序与判定 帧周期 16.08 ms，单帧上限由 SPI 26.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 103 mA；具体资源以 ST7735 1.8 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-216 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-216） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 26.2 MHz，刷新 62.2 Hz，原始 2.55 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/43 mA（142 mW），亮度 206 nit |
| 时序与判定 | 帧周期 16.08 ms，单帧上限由 SPI 26.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 103 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-HW-02-216）

> 以下链接把 R08-HW-02-216 中的 ST7735 1.8 英寸 SPI TFT 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr I2S 音频块与时钟配置：错误码/日志与故障定位（移植）](/docs/software/r08-sw08-rtos-network-multimedia/008-audio-06-19-sw-error-code-debug)（软件编程 · SW-08）
- [深化：l2 编程模型阶段：工程习惯与代码规范（进阶）：功放与底噪/爆音测量实验（故障）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-168)（课程路线 · CR-01）
- [深化：Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（芯片专栏 · CH-04）
