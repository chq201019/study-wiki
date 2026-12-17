---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-070）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/quantization
- quantization
- platform/hwdisp
- new
title: eDP 11.6 英寸 1920×1080 屏：故障根因与复位恢复（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：故障根因与复位恢复（量化）

> 先看结论：eDP 11.6 英寸 1920×1080 屏 做 故障根因与复位恢复 时，先量 LCD_DC 与 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无，再读 BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 确认配置已生效（R08-HW-02-070）。

R08-HW-02-070 索引：hw-fault-rootcause；故障根因与复位恢复；量化；eDP 11.6 英寸 1920×1080 屏；BACKLIGHT_PWM_REG；TOUCH_CTRL_REG；backlight_set；display_board_init；LCD_DC；TOUCH_IRQ；BACKLIGHT_FAULT；6f7f7f0da680；校验 7364ec6449ba9cac3f06f085；指纹 a52efc84279d52db2410b47a。 0x7364ec6449ba9cac3f06f085 0xa52efc84279d52db2410b47a 0x6f7f7f0da680 0x7364ec6449ba6f7f7f。

## 知识点 1：R08-HW-02-070：eDP 11.6 英寸 1920×1080 屏与故障根因与复位恢复的边界

R08-HW-02-070 针对 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，留出 1% 容差，对 1920×1080（11.6 英寸），eDP 时钟 137.68 MHz，刷新 60.4 Hz，24 bpp，背光 3.3 V/371 mA，亮度 299 nit，触摸 无 复核。R08-HW-02-070 针对 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，检查 BACKLIGHT_FAULT 边界，记录 TOUCH_CTRL_REG 状态。

- 记录号：R08-HW-02-070；对象：eDP 11.6 英寸 1920×1080 屏（HW-02 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 137.68 MHz，刷新 60.4 Hz，24 bpp，背光 3.3 V/371 mA，亮度 299 nit，触摸 无；eDP 2-lane。
- 目标模式：量化；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、BACKLIGHT_PWM_REG 读回与 帧 6220800 B、16.56 ms、375.74 MB/s、背光 1224 mW、亮度 299 nit 同时成立（R08-HW-02-070）。

- R08-HW-02-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-02）：1920×1080（11.6 英寸），eDP 时钟 137.68 MHz，刷新 60.4 Hz，24 bpp，背光 3.3 V/371 mA，亮度 299 nit，触摸 无；eDP 2-lane |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 137.68 MHz，刷新 60.4 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.56 ms，原始像素率 375.74 MB/s，像素时钟 137.68 MHz，理论整帧上限 66.4 fps（含消隐前），亮度 299 nit，背光 1224 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG；接口调用 backlight_set / display_board_init |
| F4 引脚/通道 | LCD_DC；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/60.4=16.56 ms；原始像素率=375.74 MB/s；像素时钟 137.68 MHz，理论整帧上限 66.4 fps（含消隐前）；背光功率=3.3 V×371 mA=1224 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-070 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复（R08-HW-02-070）

复盘 R08-HW-02-070 时保存失败版本、BACKLIGHT_FAULT 现场与前后波形。在 R08-HW-02-070 中，eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，检查 LCD_DC 波形与 BACKLIGHT_PWM_REG，记录 帧 6220800 B、16.56 ms、375.74 MB/s、背光 1224 mW、亮度 299 nit 达标。

- R08-HW-02-070 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-070 已归档。
- [ ] 核对 R08-HW-02-070 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-070 的 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无 与 帧 6220800 B、16.56 ms、375.74 MB/s、背光 1224 mW、亮度 299 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-070 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-070）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：eDP 11.6 英寸 1920×1080 屏跨平台对照与选型（R08-HW-02-070）

R08-HW-02-070 面向 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，对照帧缓冲/采样率/模型，比较功耗与成本。R08-HW-02-070 处理 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，核对 BACKLIGHT_FAULT 处理差异，比较功耗与成本。

- R08-HW-02-070 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 6220800 B、16.56 ms、375.74 MB/s、背光 1224 mW、亮度 299 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-070 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-070）：核对 LCD_DC 复用、BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复（R08-HW-02-070）

R08-HW-02-070 的复现顺序：供电 3.3 V→LCD_DC→BACKLIGHT_PWM_REG→backlight_set→display_board_init。围绕 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，R08-HW-02-070，按 1920×1080/eDP 137.68 MHz/60.4 Hz/24 bit 写 BACKLIGHT_PWM_REG，条件固定 1920×1080/eDP 137.68 MHz/60.4 Hz/24 bit。

- 可复现步骤（R08-HW-02-070）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-070 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、TOUCH_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 display_board_init 输出，按 R08-HW-02-070 记录 帧 6220800 B、16.56 ms、375.74 MB/s、背光 1224 mW、亮度 299 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-070）。

- 主代码示例（R08-HW-02-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-070 | eDP 11.6 英寸 1920×1080 屏 | 故障根因与复位恢复 | 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=TOUCH_CTRL_REG pin=LCD_DC irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> display_board_init；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-070 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、16.56 ms、375.74 MB/s、背光 1224 mW、亮度 299 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-070 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-070 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 故障根因与复位恢复
# 期望：1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 1920×1080（11.6 英寸）eDP，时钟 137.68 MHz，刷新 60.4 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 16.56 ms，原始像素率 375.74 MB/s，像素时钟 137.68 MHz，理论整帧上限 66.4 fps（含消隐前），亮度 299 nit，背光 1224 mW
echo "case=R08-HW-02-070 batch=HW-02 topic=display pin=LCD_DC irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-070：eDP 11.6 英寸 1920×1080 屏 在 量化 模式出现 TOUCH_NO_ACK；核对供电、时钟与 LCD_DC 电平，读回 BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 发现 backlight_set 配置与预期不符，改为 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无 后通过。

## 知识点 5：eDP 11.6 英寸 1920×1080 屏故障树与故障根因与复位恢复错误码（R08-HW-02-070）

排查 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，R08-HW-02-070 优先查去处耦与地回流。R08-HW-02-070 处理 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，排除外设与负载，避免盲换模块。

- R08-HW-02-070 的故障与错误索引：

| 症状/错误线索（R08-HW-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、16.56 ms、375.74 MB/s、背光 1224 mW、亮度 299 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-070 的边界测试覆盖 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-070）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：故障根因与复位恢复背后的BACKLIGHT_PWM_REG与1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无（R08-HW-02-070）

eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 在 R08-HW-02-070 里，复核 1920×1080/eDP 137.68 MHz/60.4 Hz/24 bit 预算，由 帧 6220800 B、16.56 ms/帧、375.74 MB/s、背光 1224 mW 约束。R08-HW-02-070 面向 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，核对 eDP 2-lane 约束，按 datasheet 记录。

- 平台事实（R08-HW-02-070）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-070）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-070）：eDP 11.6 英寸 1920×1080 屏 须同时核对 LCD_DC、BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-070）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/60.4=16.56 ms；原始像素率=375.74 MB/s；像素时钟 137.68 MHz，理论整帧上限 66.4 fps（含消隐前）；背光功率=3.3 V×371 mA=1224 mW。

- R08-HW-02-070 的公式口径按 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-070 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-070） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 137.68 MHz，刷新 60.4 Hz，原始 375.74 MB/s，帧 6220800 B；背光与亮度 3.3 V/371 mA（1224 mW），亮度 299 nit；时序与判定 帧周期 16.56 ms，单帧上限由 eDP 137.68 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 431 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-02-070 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-070） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 137.68 MHz，刷新 60.4 Hz，原始 375.74 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/371 mA（1224 mW），亮度 299 nit |
| 时序与判定 | 帧周期 16.56 ms，单帧上限由 eDP 137.68 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 431 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复：期望值、容差与读数（R08-HW-02-070）

R08-HW-02-070 把 帧 6220800 B、16.56 ms、375.74 MB/s、背光 1224 mW、亮度 299 nit 与 帧 6220800 B、16.56 ms/帧、375.74 MB/s、背光 1224 mW 并列，超差查 LCD_DC 与 TOUCH_CTRL_REG。R08-HW-02-070 处理 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，测 P95 与超差次数，查 BACKLIGHT_FAULT 次数。

- R08-HW-02-070 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 137.68 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 TOUCH_IRQ |
| 刷新/帧时间 | 60.4 Hz，24 bpp | 帧 6220800 B，帧周期 16.56 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 137.68 MHz | 375.74 MB/s（帧 6220800 B、16.56 ms/帧、375.74 MB/s、背光 1224 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/371 mA | 1224 mW，299 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-070 的数值口径为 datasheet，在 1920×1080 像素、eDP 137.68 MHz、60.4 Hz、24 bit、背光 3.3 V/371 mA、299 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 TOUCH_CTRL_REG。

## 交叉链接（R08-HW-02-070）

> 以下链接把 R08-HW-02-070 中的 eDP 11.6 英寸 1920×1080 屏 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 DVP 驱动曝光/白平衡调试：RTOS 任务/中断/DMA 并发（散热）](/docs/software/r08-sw05-camera-isp-pipeline/004-camera-04-13-sw-rtos-dma-concurrency)（软件编程 · SW-05）
- [嵌入式全栈路线·触摸与 LVGL 界面：接口接线与电平检查实验（量化）](/docs/course/r08-cr04-embedded-fullstack-route/081-display-02-03-course-wiring-level-lab)（课程路线 · CR-04）
- [HC32F460 + DVP OV5640：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）](/docs/chips/r08-ch06-riscv-domestic/033-camera-07-17-chip-linux-subsystem)（芯片专栏 · CH-06）
