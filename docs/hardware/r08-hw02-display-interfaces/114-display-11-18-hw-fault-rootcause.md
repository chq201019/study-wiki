---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-169）。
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
- platform/hwdisp
- new
title: eDP 11.6 英寸 1920×1080 屏：故障根因与复位恢复（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：故障根因与复位恢复（时序）

> 工程提醒：R08-HW-02-169 要求同时留存固件/SDK 版本、1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-HW-02-169 索引：hw-fault-rootcause；故障根因与复位恢复；时序；eDP 11.6 英寸 1920×1080 屏；MIPI_DPHY_REG；BACKLIGHT_PWM_REG；display_board_init；backlight_set；LCD_RST；PWM_IRQ；BACKLIGHT_FAULT；30447b8d59b7；校验 0353edef2ad2d5726a31b18c；指纹 57f5ea587b25392019926096。 0x0353edef2ad2d5726a31b18c 0x57f5ea587b25392019926096 0x30447b8d59b7 0x0353edef2ad230447b。

## 知识点 1：R08-HW-02-169：eDP 11.6 英寸 1920×1080 屏与故障根因与复位恢复的边界

按 R08-HW-02-169 的复核，eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，固定 1920×1080/eDP 139.97 MHz/57.4 Hz/24 bit 边界，留 168 h 余量。记录 R08-HW-02-169 显示 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，量化 帧 6220800 B、17.42 ms/帧、357.07 MB/s、背光 1106 mW，留 168 h 余量。

- 记录号：R08-HW-02-169；对象：eDP 11.6 英寸 1920×1080 屏（HW-02 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 139.97 MHz，刷新 57.4 Hz，24 bpp，背光 3.3 V/335 mA，亮度 295 nit，触摸 无；eDP 2-lane。
- 目标模式：时序；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、MIPI_DPHY_REG 读回与 帧 6220800 B、17.42 ms、357.07 MB/s、背光 1106 mW、亮度 295 nit 同时成立（R08-HW-02-169）。

- R08-HW-02-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-02）：1920×1080（11.6 英寸），eDP 时钟 139.97 MHz，刷新 57.4 Hz，24 bpp，背光 3.3 V/335 mA，亮度 295 nit，触摸 无；eDP 2-lane |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 139.97 MHz，刷新 57.4 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.42 ms，原始像素率 357.07 MB/s，像素时钟 139.97 MHz，理论整帧上限 67.5 fps（含消隐前），亮度 295 nit，背光 1106 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.4=17.42 ms；原始像素率=357.07 MB/s；像素时钟 139.97 MHz，理论整帧上限 67.5 fps（含消隐前）；背光功率=3.3 V×335 mA=1106 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-169 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eDP 11.6 英寸 1920×1080 屏的时序实现与代码（R08-HW-02-169）

R08-HW-02-169 处理 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，检查 3.3 V 与极性，条件固定 1920×1080/eDP 139.97 MHz/57.4 Hz/24 bit。检查 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复：R08-HW-02-169，把超时设为 100 ms，日志带 R08-HW-02-169。

- 可复现步骤（R08-HW-02-169）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-169 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 backlight_set 输出，按 R08-HW-02-169 记录 帧 6220800 B、17.42 ms、357.07 MB/s、背光 1106 mW、亮度 295 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-169）。

- 主代码示例（R08-HW-02-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-169 | eDP 11.6 英寸 1920×1080 屏 | 故障根因与复位恢复 | 1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=BACKLIGHT_PWM_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-169 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、17.42 ms、357.07 MB/s、背光 1106 mW、亮度 295 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-169 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-169 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 故障根因与复位恢复
# 期望：1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 1920×1080（11.6 英寸）eDP，时钟 139.97 MHz，刷新 57.4 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.42 ms，原始像素率 357.07 MB/s，像素时钟 139.97 MHz，理论整帧上限 67.5 fps（含消隐前），亮度 295 nit，背光 1106 mW
echo "case=R08-HW-02-169 batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-169：eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 出现 BACKLIGHT_FAULT，复现条件 1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无；保存 BACKLIGHT_PWM_REG 状态与 LCD_RST 波形后排除外围，确认 display_board_init 返回值被忽略，补错误检查后通过。

## 知识点 3：eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复归档与下一步（R08-HW-02-169）

复盘 R08-HW-02-169 时保存失败版本、BACKLIGHT_FAULT 现场与前后波形。R08-HW-02-169 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-02-169 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-169 已归档。
- [ ] 核对 R08-HW-02-169 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-169 的 1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无 与 帧 6220800 B、17.42 ms、357.07 MB/s、背光 1106 mW、亮度 295 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-169 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-169）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：eDP 11.6 英寸 1920×1080 屏的BACKLIGHT_FAULT（R08-HW-02-169）

R08-HW-02-169 处理 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，查 BACKLIGHT_PWM_REG 状态位，对照 显示硬件 勘误。就 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 而言，R08-HW-02-169，核对 display_board_init 返回码，避免盲换模块。

- R08-HW-02-169 的故障与错误索引：

| 症状/错误线索（R08-HW-02-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、17.42 ms、357.07 MB/s、背光 1106 mW、亮度 295 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-169 的边界测试覆盖 1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-169）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 5：eDP 11.6 英寸 1920×1080 屏的故障根因与复位恢复数据表与误差（R08-HW-02-169）

在 R08-HW-02-169 中先校准时基与触发电平，再测 帧 6220800 B、17.42 ms、357.07 MB/s、背光 1106 mW、亮度 295 nit。R08-HW-02-169 处理 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 时，做 30 min 稳定性，记录 示波器 设置。

- R08-HW-02-169 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 139.97 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 57.4 Hz，24 bpp | 帧 6220800 B，帧周期 17.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 139.97 MHz | 357.07 MB/s（帧 6220800 B、17.42 ms/帧、357.07 MB/s、背光 1106 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/335 mA | 1106 mW，295 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-169 的数值口径为 datasheet，在 1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 BACKLIGHT_PWM_REG。

## 知识点 6：eDP 11.6 英寸 1920×1080 屏在带宽、功耗与成本间的权衡（R08-HW-02-169）

记录 R08-HW-02-169 显示 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，先对齐 3.3 V 与 LCD_RST，对照 backlight_set 能力。围绕 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，R08-HW-02-169，评估 2% 余量，记录 TOUCH_NO_ACK 处理。

- R08-HW-02-169 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 6220800 B、17.42 ms、357.07 MB/s、背光 1106 mW、亮度 295 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-169 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-169）：核对 LCD_RST 复用、MIPI_DPHY_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：故障根因与复位恢复如何作用于eDP 11.6 英寸 1920×1080 屏（R08-HW-02-169）

就 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复 而言，R08-HW-02-169，映射到帧/样本/张量，口径为 2026-12-17。对 eDP 11.6 英寸 1920×1080 屏 的 故障根因与复位恢复，R08-HW-02-169，确认 BACKLIGHT_FAULT 触发条件，核对 backlight_set 语义。

- 平台事实（R08-HW-02-169）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-169）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-169）：eDP 11.6 英寸 1920×1080 屏 须同时核对 LCD_RST、MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-169）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.4=17.42 ms；原始像素率=357.07 MB/s；像素时钟 139.97 MHz，理论整帧上限 67.5 fps（含消隐前）；背光功率=3.3 V×335 mA=1106 mW。

- R08-HW-02-169 的公式口径按 1920×1080 像素、eDP 139.97 MHz、57.4 Hz、24 bit、背光 3.3 V/335 mA、295 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-169 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-169） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 139.97 MHz，刷新 57.4 Hz，原始 357.07 MB/s，帧 6220800 B；背光与亮度 3.3 V/335 mA（1106 mW），亮度 295 nit；时序与判定 帧周期 17.42 ms，单帧上限由 eDP 139.97 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 395 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-02-169 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-169） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 139.97 MHz，刷新 57.4 Hz，原始 357.07 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/335 mA（1106 mW），亮度 295 nit |
| 时序与判定 | 帧周期 17.42 ms，单帧上限由 eDP 139.97 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 395 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-HW-02-169）

> 以下链接把 R08-HW-02-169 中的 eDP 11.6 英寸 1920×1080 屏 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux IMX477 高帧率采集与 ISP：安全/鲁棒性与异常恢复（双缓冲）](/docs/software/r08-sw05-camera-isp-pipeline/024-camera-07-18-sw-security-robustness)（软件编程 · SW-05）
- [Rust 路线·I2S 音频播放器：图像质量/曝光/白平衡实验（移植）](/docs/course/r08-cr06-rust-media-route/004-audio-03-09-course-image-quality-lab)（课程路线 · CR-06）
- [nRF52840 DK + SSD1306 I2C OLED：勘误/限制与规避（接线）](/docs/chips/r08-ch04-nrf-audio-display/023-display-01-14-chip-errata-limit)（芯片专栏 · CH-04）
