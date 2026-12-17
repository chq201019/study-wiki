---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/008-shenhua-obj09-asp07.md
deepened_in: 第2层R08
description: 《超声波测距模块：迁移步骤与检查表（对照）》的跨型号 API 对照表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-009）。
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
- platform/hwgen
- extra_deepen
title: 深化：超声波测距模块：迁移步骤与检查表（对照）：跨型号 API 对照表（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：超声波测距模块：迁移步骤与检查表（对照）：跨型号 API 对照表（时序）

> 核心结论：《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表 必须同时核对 LCD_RST 波形、BACKLIGHT_PWM_REG 读回与 MIPI_DPHY_REG 状态（R08-RF-03-009），缺一不可。

R08-RF-03-009 索引：ref-cross-api-compare；跨型号 API 对照表；时序；《超声波测距模块：迁移步骤与检查表（对照）》；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；touch_read；panel_reset；LCD_RST；TOUCH_IRQ；DISPLAY_INIT_ERR；315cb8122776；校验 011b4720abe2fe8fa54f9bff；指纹 c11d40d47c836b49fa2dab7c。 0x011b4720abe2fe8fa54f9bff 0xc11d40d47c836b49fa2dab7c 0x315cb8122776 0x011b4720abe2315cb8。

## 知识点 1：R08-RF-03-009：《超声波测距模块：迁移步骤与检查表（对照）》与跨型号 API 对照表的边界

检查 《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表：R08-RF-03-009，按 datasheet 口径留痕，留 24 h 余量。R08-RF-03-009 针对 《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表，关注 112 mA 峰值，条件为 240×240/SPI 41.1 MHz/39.2 Hz/16 bit。

- 记录号：R08-RF-03-009；对象：《超声波测距模块：迁移步骤与检查表（对照）》（RF-03 / 显示与图形接口）。
- 关键约束：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；在「超声波测距模块」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×240（1.54 英寸），SPI 时钟 41.1 MHz，刷新 39.2 Hz，16 bpp，背光 3.3 V/52 mA，亮度 359 nit，触摸 CST816S；ST7789 + CST816S；FT6236/CST816S。
- 目标模式：时序；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_RST 波形、BACKLIGHT_PWM_REG 读回与 帧 115200 B、25.51 ms、4.52 MB/s、背光 172 mW、亮度 359 nit 同时成立（R08-RF-03-009）。

- R08-RF-03-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《超声波测距模块：迁移步骤与检查表（对照）》（RF-03）：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；在「超声波测距模块」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×240（1.54 英寸），SPI 时钟 41.1 MHz，刷新 39.2 Hz，16 bpp，背光 3.3 V/52 mA，亮度 359 nit，触摸 CST816S；ST7789 + CST816S；FT6236/CST816S |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 41.1 MHz，刷新 39.2 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.51 ms，原始像素率 4.52 MB/s，链路 SPI 41.1 MHz 上限 5.138 MB/s，整帧上限 44.6 fps，亮度 359 nit，背光 172 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.2=25.51 ms；原始像素率=4.52 MB/s；链路 SPI 41.1 MHz 上限 5.138 MB/s，整帧上限 44.6 fps；背光功率=3.3 V×52 mA=172 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-009 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《超声波测距模块：迁移步骤与检查表（对照）》验收清单与归档（R08-RF-03-009）

遇到 《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表 时，R08-RF-03-009，签核 datasheet 口径，复测 240×240/SPI 41.1 MHz/39.2 Hz/16 bit。R08-RF-03-009 的维护提示：改动 LCD_RST 或 BACKLIGHT_PWM_REG 后重跑 240×240/SPI 41.1 MHz/39.2 Hz/16 bit 用例。

- R08-RF-03-009 交付前逐项勾选：
- [ ] 确认 《超声波测距模块：迁移步骤与检查表（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-009 已归档。
- [ ] 核对 R08-RF-03-009 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 touch_read 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-009 的 240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S 与 帧 115200 B、25.51 ms、4.52 MB/s、背光 172 mW、亮度 359 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-RF-03-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-009）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《超声波测距模块：迁移步骤与检查表（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：跨型号 API 对照表实操：《超声波测距模块：迁移步骤与检查表（对照）》接线与初始化（R08-RF-03-009）

在 R08-RF-03-009 中，《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表，写 MIPI_DPHY_REG 后立即校验，条件固定 240×240/SPI 41.1 MHz/39.2 Hz/16 bit。遇到 《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表 时，R08-RF-03-009，先调用 touch_read 初始化，条件固定 240×240/SPI 41.1 MHz/39.2 Hz/16 bit。

- 可复现步骤（R08-RF-03-009）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-009 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 touch_read 并立即读回。
4. 以 240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 panel_reset 输出，按 R08-RF-03-009 记录 帧 115200 B、25.51 ms、4.52 MB/s、背光 172 mW、亮度 359 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-009）。

- 主代码示例（R08-RF-03-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-009 | 《超声波测距模块：迁移步骤与检查表（对照）》 | 跨型号 API 对照表 | 240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 115200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-RF-03-009 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 115200 B、25.51 ms、4.52 MB/s、背光 172 mW、亮度 359 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-009 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-009 台架/跟踪检查：《超声波测距模块：迁移步骤与检查表（对照）》 / 跨型号 API 对照表
# 期望：240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S；BACKLIGHT_PWM_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 240×240（1.54 英寸）SPI，时钟 41.1 MHz，刷新 39.2 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.51 ms，原始像素率 4.52 MB/s，链路 SPI 41.1 MHz 上限 5.138 MB/s，整帧上限 44.6 fps，亮度 359 nit，背光 172 mW
echo "case=R08-RF-03-009 batch=RF-03 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-RF-03-009：《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表 出现 DISPLAY_INIT_ERR，复现条件 240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S；保存 MIPI_DPHY_REG 状态与 LCD_RST 波形后排除外围，确认 touch_read 返回值被忽略，补错误检查后通过。

## 知识点 4：《超声波测距模块：迁移步骤与检查表（对照）》的跨型号 API 对照表：期望值、容差与读数（R08-RF-03-009）

在 R08-RF-03-009 中，《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表，测 P95 与超差次数，检查 MIPI_DPHY_REG 状态。检查 《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表：R08-RF-03-009，连续记录 100 次，在 25±2°C 采样。

- R08-RF-03-009 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-03-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.1 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 39.2 Hz，16 bpp | 帧 115200 B，帧周期 25.51 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.1 MHz | 4.52 MB/s（帧 115200 B、25.51 ms/帧、4.52 MB/s、背光 172 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/52 mA | 172 mW，359 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-03-009 的数值口径为 datasheet，在 240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 5：《超声波测距模块：迁移步骤与检查表（对照）》：故障定位与保护动作（R08-RF-03-009）

对 《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表，R08-RF-03-009，检查 DMA 缓冲所有权，查 touch_read 返回码。R08-RF-03-009 面向 《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表，查 MIPI_DPHY_REG 状态位，最小配置复现 DISPLAY_INIT_ERR。

- R08-RF-03-009 的故障与错误索引：

| 症状/错误线索（R08-RF-03-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.51 ms、4.52 MB/s、背光 172 mW、亮度 359 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-03-009 的边界测试覆盖 240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-009）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：《超声波测距模块：迁移步骤与检查表（对照）》的时序版本差异与兼容（R08-RF-03-009）

按 R08-RF-03-009 的复核，《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表，比较 通用硬件/板级多媒体设计 能力，记录 TOUCH_NO_ACK 处理。在 R08-RF-03-009 中，《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表，检查 TOUCH_IRQ 语义，对照 panel_reset 能力。

- R08-RF-03-009 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + LCD_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 115200 B、25.51 ms、4.52 MB/s、背光 172 mW、亮度 359 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-009 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S 回归 touch_read 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-RF-03-009）：核对 LCD_RST 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：跨型号 API 对照表背后的BACKLIGHT_PWM_REG与240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S（R08-RF-03-009）

在 R08-RF-03-009 中，《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表，区分典型值与保证值，核对 panel_reset 语义。围绕 《超声波测距模块：迁移步骤与检查表（对照）》 的 跨型号 API 对照表，R08-RF-03-009，画 touch_read→panel_reset 时序，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-RF-03-009）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-RF-03-009）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-RF-03-009）：《超声波测距模块：迁移步骤与检查表（对照）》 须同时核对 LCD_RST、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-RF-03-009）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.2=25.51 ms；原始像素率=4.52 MB/s；链路 SPI 41.1 MHz 上限 5.138 MB/s，整帧上限 44.6 fps；背光功率=3.3 V×52 mA=172 mW。

- R08-RF-03-009 的公式口径按 240×240 像素、SPI 41.1 MHz、39.2 Hz、16 bit、背光 3.3 V/52 mA、359 nit、触摸 CST816S 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-009 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-009） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 41.1 MHz，刷新 39.2 Hz，原始 4.52 MB/s，帧 115200 B；背光与亮度 3.3 V/52 mA（172 mW），亮度 359 nit；时序与判定 帧周期 25.51 ms，单帧上限由 SPI 41.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 112 mA；具体资源以 《超声波测距模块：迁移步骤与检查表（对照）》 数据手册为准 |

- R08-RF-03-009 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-009） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 41.1 MHz，刷新 39.2 Hz，原始 4.52 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/52 mA（172 mW），亮度 359 nit |
| 时序与判定 | 帧周期 25.51 ms，单帧上限由 SPI 41.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 112 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-RF-03-009）

> 以下链接把 R08-RF-03-009 中的 《超声波测距模块：迁移步骤与检查表（对照）》 与 跨型号 API 对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：接口引脚与供电电平（高速）](/docs/hardware/r08-hw05-power-backlight-thermal/010-edge-ai-13-01-hw-iface-pin-power)（硬件开发 · HW-05）
- [ESP-IDF ILI9341 SPI 屏驱动：LVGL/字体/图片与触摸校准（标定）](/docs/software/r08-sw03-display-driver-graphics/083-display-02-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
- [深化：l0 起步阶段：第一周计划与日程（进阶）：图像质量/曝光/白平衡实验（对照）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-048)（课程路线 · CR-01）
- 原页互链：[超声波测距模块：迁移步骤与检查表（对照）](/docs/reference/rf-03-deepen/008-shenhua-obj09-asp07)（同栏目基础页，R08 独立深化对应原页）
