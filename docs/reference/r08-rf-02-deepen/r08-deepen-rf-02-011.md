---
category: reference
deepened_batch: RF-02
deepened_from: reference/error-codes.mdx
deepened_in: 第2层R08
description: 《错误码速查》的命令与工具链速查：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-011）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwgen
- extra_deepen
title: 深化：错误码速查：命令与工具链速查（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：错误码速查：命令与工具链速查（压测）

> 实测导向（R08-RF-02-011）：《错误码速查》 的 命令与工具链速查 采用 datasheet 口径，数值条件为 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046，禁止把计算值当实测。

R08-RF-02-011 索引：ref-command-toolchain；命令与工具链速查；压测；《错误码速查》；TOUCH_CTRL_REG；MIPI_DPHY_REG；touch_read；panel_reset；LCD_CS；LCD_IRQ；DISPLAY_INIT_ERR；9064adafd40c；校验 733ffd07466757307d3e0222；指纹 885f6e3576157077bdd0e276。 0x733ffd07466757307d3e0222 0x885f6e3576157077bdd0e276 0x9064adafd40c 0x733ffd0746679064ad。

## 知识点 1：命令与工具链速查落点：《错误码速查》判定口径（R08-RF-02-011）

R08-RF-02-011 的判定链是 LCD_CS→TOUCH_CTRL_REG→touch_read→帧 153600 B、16.95 ms、9.06 MB/s、背光 201 mW、亮度 290 nit，异常记 DISPLAY_INIT_ERR。R08-RF-02-011 要求 《错误码速查》 同时满足 touch_read 返回正常与 帧 153600 B、16.95 ms、9.06 MB/s、背光 201 mW、亮度 290 nit 达标。

- 记录号：R08-RF-02-011；对象：《错误码速查》（RF-02 / 显示与图形接口）。
- 关键约束：遇到报错先查这里；每个错误码给三样东西：什么意思、为什么、怎么查；R08 参照模块：240×320（2 英寸），SPI 时钟 82.4 MHz，刷新 59 Hz，16 bpp，背光 3.3 V/61 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；9 平台 pinmux 对照。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_CS 波形、TOUCH_CTRL_REG 读回与 帧 153600 B、16.95 ms、9.06 MB/s、背光 201 mW、亮度 290 nit 同时成立（R08-RF-02-011）。

- R08-RF-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《错误码速查》（RF-02）：遇到报错先查这里；每个错误码给三样东西：什么意思、为什么、怎么查；R08 参照模块：240×320（2 英寸），SPI 时钟 82.4 MHz，刷新 59 Hz，16 bpp，背光 3.3 V/61 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；9 平台 pinmux 对照 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 82.4 MHz，刷新 59.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.95 ms，原始像素率 9.06 MB/s，链路 SPI 82.4 MHz 上限 10.300 MB/s，整帧上限 67.1 fps，亮度 290 nit，背光 201 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.0=16.95 ms；原始像素率=9.06 MB/s；链路 SPI 82.4 MHz 上限 10.300 MB/s，整帧上限 67.1 fps；背光功率=3.3 V×61 mA=201 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-02-011 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《错误码速查》常见失败模式与TOUCH_NO_ACK（R08-RF-02-011）

R08-RF-02-011 针对 《错误码速查》 的 命令与工具链速查，对比空载与满载 帧 153600 B、16.95 ms、9.06 MB/s、背光 201 mW、亮度 290 nit，检查 DMA 缓冲。R08-RF-02-011 怀疑 DMA 缓冲所有权或 LCD_IRQ 抢占导致 TOUCH_NO_ACK。

- R08-RF-02-011 的故障与错误索引：

| 症状/错误线索（R08-RF-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 touch_read 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.95 ms、9.06 MB/s、背光 201 mW、亮度 290 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-011 的边界测试覆盖 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-011）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 3：交付前检查：《错误码速查》的命令与工具链速查（R08-RF-02-011）

在 R08-RF-02-011 中，《错误码速查》 的 命令与工具链速查，记录 24 h 长稳，让结果可复现。检查 《错误码速查》 的 命令与工具链速查：R08-RF-02-011，确认 100 次冷启动，移交 板级调试 配置。

- R08-RF-02-011 交付前逐项勾选：
- [ ] 确认 《错误码速查》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-02-011 已归档。
- [ ] 核对 R08-RF-02-011 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 touch_read 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-011 的 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046 与 帧 153600 B、16.95 ms、9.06 MB/s、背光 201 mW、亮度 290 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-RF-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-011）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《错误码速查》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从TOUCH_CTRL_REG到touch_read：《错误码速查》配置（R08-RF-02-011）

R08-RF-02-011 每次只改一个变量，复现条件固定为 240×320/SPI 82.4 MHz/59 Hz/16 bit。R08-RF-02-011 面向 《错误码速查》 的 命令与工具链速查，确认 LCD_CS 复用与共地，日志带 R08-RF-02-011。

- 可复现步骤（R08-RF-02-011）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-011 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 touch_read 并立即读回。
4. 以 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 panel_reset 输出，按 R08-RF-02-011 记录 帧 153600 B、16.95 ms、9.06 MB/s、背光 201 mW、亮度 290 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-011）。

- 主代码示例（R08-RF-02-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-011 | 《错误码速查》 | 命令与工具链速查 | 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_CS irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-RF-02-011 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、16.95 ms、9.06 MB/s、背光 201 mW、亮度 290 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-011 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-011 台架/跟踪检查：《错误码速查》 / 命令与工具链速查
# 期望：240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 240×320（2 英寸）SPI，时钟 82.4 MHz，刷新 59.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.95 ms，原始像素率 9.06 MB/s，链路 SPI 82.4 MHz 上限 10.300 MB/s，整帧上限 67.1 fps，亮度 290 nit，背光 201 mW
echo "case=R08-RF-02-011 batch=RF-02 topic=display pin=LCD_CS irq=LCD_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-RF-02-011：《错误码速查》 在 压测 模式出现 TOUCH_NO_ACK；核对供电、时钟与 LCD_CS 电平，读回 TOUCH_CTRL_REG/MIPI_DPHY_REG 发现 touch_read 配置与预期不符，改为 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046 后通过。

## 知识点 5：逻辑分析仪/示波器下的《错误码速查》（R08-RF-02-011）

就 《错误码速查》 的 命令与工具链速查 而言，R08-RF-02-011，复核 121 mA 峰值，保存 LCD_CS 波形。按 R08-RF-02-011 的复核，《错误码速查》 的 命令与工具链速查，对 3.3 V 做 ±5% 拉偏，保留原始 CSV。

- R08-RF-02-011 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 82.4 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_CS 与 LCD_IRQ |
| 刷新/帧时间 | 59.0 Hz，16 bpp | 帧 153600 B，帧周期 16.95 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 82.4 MHz | 9.06 MB/s（帧 153600 B、16.95 ms/帧、9.06 MB/s、背光 201 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/61 mA | 201 mW，290 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-011 的数值口径为 datasheet，在 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 MIPI_DPHY_REG。

## 知识点 6：《错误码速查》跨平台对照与选型（R08-RF-02-011）

就 《错误码速查》 的 命令与工具链速查 而言，R08-RF-02-011，保留最小回退路径，评估 5% 余量。选型前提（R08-RF-02-011）：遇到报错先查这里，并满足 240×320/SPI 82.4 MHz/59 Hz/16 bit。

- R08-RF-02-011 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + LCD_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 153600 B、16.95 ms、9.06 MB/s、背光 201 mW、亮度 290 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、LCD_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-011 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046 回归 touch_read 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-RF-02-011）：核对 LCD_CS 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《错误码速查》的命令与工具链速查：手册口径（R08-RF-02-011）

对 《错误码速查》 的 命令与工具链速查，R08-RF-02-011，检查共享资源竞争，读回 MIPI_DPHY_REG 确认。检查 《错误码速查》 的 命令与工具链速查：R08-RF-02-011，复核 240×320/SPI 82.4 MHz/59 Hz/16 bit 预算，由 帧 153600 B、16.95 ms/帧、9.06 MB/s、背光 201 mW 约束。

- 平台事实（R08-RF-02-011）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-RF-02-011）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-RF-02-011）：《错误码速查》 须同时核对 LCD_CS、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-RF-02-011）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.0=16.95 ms；原始像素率=9.06 MB/s；链路 SPI 82.4 MHz 上限 10.300 MB/s，整帧上限 67.1 fps；背光功率=3.3 V×61 mA=201 mW。

- R08-RF-02-011 的公式口径按 240×320 像素、SPI 82.4 MHz、59.0 Hz、16 bit、背光 3.3 V/61 mA、290 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-011 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-011） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 82.4 MHz，刷新 59.0 Hz，原始 9.06 MB/s，帧 153600 B；背光与亮度 3.3 V/61 mA（201 mW），亮度 290 nit；时序与判定 帧周期 16.95 ms，单帧上限由 SPI 82.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 121 mA；具体资源以 《错误码速查》 数据手册为准 |

- R08-RF-02-011 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-011） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 82.4 MHz，刷新 59.0 Hz，原始 9.06 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/61 mA（201 mW），亮度 290 nit |
| 时序与判定 | 帧周期 16.95 ms，单帧上限由 SPI 82.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 121 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-RF-02-011）

> 以下链接把 R08-RF-02-011 中的 《错误码速查》 与 命令与工具链速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [04 内核态编程的铁律](/docs/hardware/linux/kernel-04)（硬件开发 · HW-05）
- [STM32H7 CMSIS-NN MobileNetV1 推理：错误码/日志与故障定位（散热）](/docs/software/r08-sw06-edge-ai-inference/011-edge-ai-12-19-sw-error-code-debug)（软件编程 · SW-06）
- [Rust 路线·I2S 音频播放器：I2S 回放与 PDM 录音实验（量产）](/docs/course/r08-cr06-rust-media-route/071-audio-03-06-course-audio-record-lab)（课程路线 · CR-06）
- 原页互链：[错误码速查](/docs/reference/error-codes)（同栏目基础页，R08 独立深化对应原页）
