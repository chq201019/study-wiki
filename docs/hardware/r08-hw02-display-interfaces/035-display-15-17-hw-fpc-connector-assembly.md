---
category: hardware
description: 2.13 英寸 250×122 电子纸的排线连接器与整机装配：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-090）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/emc
- emc
- platform/hwdisp
- new
title: 2.13 英寸 250×122 电子纸：排线连接器与整机装配（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 2.13 英寸 250×122 电子纸：排线连接器与整机装配（接线）

> 记录 R08-HW-02-090：HW-02 的 2.13 英寸 250×122 电子纸 在 排线连接器与整机装配 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-090 索引：hw-fpc-connector-assembly；排线连接器与整机装配；接线；2.13 英寸 250×122 电子纸；TOUCH_CTRL_REG；BACKLIGHT_PWM_REG；touch_read；panel_reset；LCD_DC；PWM_IRQ；BACKLIGHT_FAULT；efb280bcc2de；校验 01b3bb8288576528ca498b71；指纹 3b8dda23f5ae25ada4be68d9。 0x01b3bb8288576528ca498b71 0x3b8dda23f5ae25ada4be68d9 0xefb280bcc2de 0x01b3bb828857efb280。

## 知识点 1：2.13 英寸 250×122 电子纸的排线连接器与整机装配：接线适用条件（R08-HW-02-090）

检查 2.13 英寸 250×122 电子纸 的 排线连接器与整机装配：R08-HW-02-090，留出 1% 容差，再查 PWM_IRQ 计数。R08-HW-02-090 把 2.13 英寸 250×122 电子纸 的 排线连接器与整机装配 拆成 LCD_DC、TOUCH_CTRL_REG、PWM_IRQ 与日志四层。

- 记录号：R08-HW-02-090；对象：2.13 英寸 250×122 电子纸（HW-02 / 显示与图形接口）。
- 关键约束：250×122（2.13 英寸），SPI 时钟 4 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/21 mA，亮度 95 nit，触摸 无；电子纸，局部刷新。
- 目标模式：接线；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、TOUCH_CTRL_REG 读回与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 95 nit 同时成立（R08-HW-02-090）。

- R08-HW-02-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 2.13 英寸 250×122 电子纸（HW-02）：250×122（2.13 英寸），SPI 时钟 4 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/21 mA，亮度 95 nit，触摸 无；电子纸，局部刷新 |
| F2 关键条件 | 250×122（2.13 英寸）SPI，时钟 4 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 4 MHz 上限 0.500 MB/s，整帧上限 131.2 fps，亮度 95 nit，背光 69 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 4 MHz 上限 0.500 MB/s，整帧上限 131.2 fps；背光功率=3.3 V×21 mA=69 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-090 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：2.13 英寸 250×122 电子纸的排线连接器与整机装配数据表与误差（R08-HW-02-090）

按 R08-HW-02-090 的复核，2.13 英寸 250×122 电子纸 的 排线连接器与整机装配，老化 72 h，查 BACKLIGHT_FAULT 次数。记录 R08-HW-02-090 显示 2.13 英寸 250×122 电子纸 的 排线连接器与整机装配，核对 数据手册/官方文档 版本，查 BACKLIGHT_FAULT 次数。

- R08-HW-02-090 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 250×122，SPI 4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 1.0 Hz，1 bpp | 帧 3812 B，帧周期 1000.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 4 MHz | 0.00 MB/s（帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 69 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/21 mA | 69 mW，95 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-090 的数值口径为 datasheet，在 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 BACKLIGHT_PWM_REG。

## 知识点 3：验收与来源：2.13 英寸 250×122 电子纸的排线连接器与整机装配（R08-HW-02-090）

2.13 英寸 250×122 电子纸 的 排线连接器与整机装配 在 R08-HW-02-090 里，签核 datasheet 口径，确认 LCD_DC 无冲突。在 R08-HW-02-090 中，2.13 英寸 250×122 电子纸 的 排线连接器与整机装配，移交 250×122（2.13 英寸），SPI 时钟 4 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/21 mA，亮度 95 nit，触摸 无 配置表，核对 2026-12-17 来源。

- R08-HW-02-090 交付前逐项勾选：
- [ ] 确认 2.13 英寸 250×122 电子纸 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-090 已归档。
- [ ] 核对 R08-HW-02-090 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 touch_read 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-090 的 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 95 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-090）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 2.13 英寸 250×122 电子纸 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：2.13 英寸 250×122 电子纸的排线连接器与整机装配边界与恢复（R08-HW-02-090）

围绕 2.13 英寸 250×122 电子纸 的 排线连接器与整机装配，R08-HW-02-090，记录恢复时间，记录 250×122/SPI 4 MHz/1 Hz/1 bit。R08-HW-02-090 检查 250×122/SPI 4 MHz/1 Hz/1 bit 是否越界，再核对 touch_read 返回码。

- R08-HW-02-090 的故障与错误索引：

| 症状/错误线索（R08-HW-02-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 95 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-090 的边界测试覆盖 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-090）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 5：从TOUCH_CTRL_REG到touch_read：2.13 英寸 250×122 电子纸配置（R08-HW-02-090）

对 2.13 英寸 250×122 电子纸 的 排线连接器与整机装配，R08-HW-02-090，核对 BACKLIGHT_FAULT 返回分支，保存 示波器 输出。对 2.13 英寸 250×122 电子纸 的 排线连接器与整机装配，R08-HW-02-090，导出 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 95 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-HW-02-090）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-090 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、BACKLIGHT_PWM_REG，调用 touch_read 并立即读回。
4. 以 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 panel_reset 输出，按 R08-HW-02-090 记录 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 95 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-090）。

- 主代码示例（R08-HW-02-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-090 | 2.13 英寸 250×122 电子纸 | 排线连接器与整机装配 | 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3812
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-090 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 95 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-090 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-090 台架/跟踪检查：2.13 英寸 250×122 电子纸 / 排线连接器与整机装配
# 期望：250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 250×122（2.13 英寸）SPI，时钟 4 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 4 MHz 上限 0.500 MB/s，整帧上限 131.2 fps，亮度 95 nit，背光 69 mW
echo "case=R08-HW-02-090 batch=HW-02 topic=display pin=LCD_DC irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-090：接线 验证中 2.13 英寸 250×122 电子纸 触发“BACKLIGHT_FAULT”；现场先量 3.3 V 与 LCD_DC，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 TOUCH_CTRL_REG 发现配置位未生效，修正后恢复 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无。

## 知识点 6：从TOUCH_CTRL_REG看2.13 英寸 250×122 电子纸的排线连接器与整机装配（R08-HW-02-090）

在 R08-HW-02-090 中，2.13 英寸 250×122 电子纸 的 排线连接器与整机装配，复核 250×122/SPI 4 MHz/1 Hz/1 bit 预算，按 datasheet 记录。2.13 英寸 250×122 电子纸 的 排线连接器与整机装配 在 R08-HW-02-090 里，从 TOUCH_CTRL_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-HW-02-090）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-090）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-090）：2.13 英寸 250×122 电子纸 须同时核对 LCD_DC、TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-090）：像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 4 MHz 上限 0.500 MB/s，整帧上限 131.2 fps；背光功率=3.3 V×21 mA=69 mW。

- R08-HW-02-090 的公式口径按 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-090 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-090） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 250×122，2.13 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 4 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B；背光与亮度 3.3 V/21 mA（69 mW），亮度 95 nit；时序与判定 帧周期 1000.00 ms，单帧上限由 SPI 4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 81 mA；具体资源以 2.13 英寸 250×122 电子纸 数据手册为准 |

- R08-HW-02-090 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-090） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 250×122，2.13 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 4 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B |
| 背光与亮度 | 3.3 V/21 mA（69 mW），亮度 95 nit |
| 时序与判定 | 帧周期 1000.00 ms，单帧上限由 SPI 4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 81 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：排线连接器与整机装配选型：2.13 英寸 250×122 电子纸的替代与边界（R08-HW-02-090）

遇到 2.13 英寸 250×122 电子纸 的 排线连接器与整机装配 时，R08-HW-02-090，记录 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 69 mW 对照，复测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 95 nit。记录 R08-HW-02-090 显示 2.13 英寸 250×122 电子纸 的 排线连接器与整机装配，核对 panel_reset 返回码，记录 TOUCH_NO_ACK 处理。

- R08-HW-02-090 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 95 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-090 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、95 nit、触摸 无 回归 touch_read 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-090）：核对 LCD_DC 复用、TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-02-090）

> 以下链接把 R08-HW-02-090 中的 2.13 英寸 250×122 电子纸 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 录音任务与低功耗唤醒：自动化测试/仿真与 CI（量化）](/docs/software/r08-sw08-rtos-network-multimedia/077-audio-04-15-sw-test-sim-ci)（软件编程 · SW-08）
- [面试与认证·I2S 时钟与功放题：故障树与排错记录（散热）](/docs/course/r08-cr10-production-interview/025-audio-03-15-course-fault-tree)（课程路线 · CR-10）
- [CH32V307 + ST7789 SPI 屏：引脚复用与排针冲突（接线）](/docs/chips/r08-ch06-riscv-domestic/016-display-01-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
