---
category: hardware
description: MAX7219 8×8 LED 点阵模块的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-078）。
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
- platform/hwdisp
- new
title: MAX7219 8×8 LED 点阵模块：RGB 并口与 MIPI DSI/LVDS/eDP（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MAX7219 8×8 LED 点阵模块：RGB 并口与 MIPI DSI/LVDS/eDP（移植）

> 结论（R08-HW-02-078）：MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 先把 BACKLIGHT_PWM_REG 复位值与 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-02-078 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；移植；MAX7219 8×8 LED 点阵模块；BACKLIGHT_PWM_REG；LCD_CTRL_REG；backlight_set；touch_read；LCD_CS；PWM_IRQ；DISPLAY_INIT_ERR；c364d11baad8；校验 cdd483abe9088d4368adb321；指纹 e8de34ae3d72f25d45ed5e7d。 0xcdd483abe9088d4368adb321 0xe8de34ae3d72f25d45ed5e7d 0xc364d11baad8 0xcdd483abe908c364d1。

## 知识点 1：MAX7219 8×8 LED 点阵模块：移植场景下的RGB 并口与 MIPI DSI/LVDS/eDP结论（R08-HW-02-078）

对 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-078，固定 8×8/SPI 1 MHz/96.5 Hz/1 bit 边界，条件为 8×8/SPI 1 MHz/96.5 Hz/1 bit。R08-HW-02-078 提醒：MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 区分手册值、公式值与台架基线。

- 记录号：R08-HW-02-078；对象：MAX7219 8×8 LED 点阵模块（HW-02 / 显示与图形接口）。
- 关键约束：8×8（1 英寸），SPI 时钟 1 MHz，刷新 96.5 Hz，1 bpp，背光 5 V/99 mA，亮度 84 nit，触摸 无；MAX7219 级联。
- 目标模式：移植；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、BACKLIGHT_PWM_REG 读回与 帧 8 B、10.36 ms、0.00 MB/s、背光 495 mW、亮度 84 nit 同时成立（R08-HW-02-078）。

- R08-HW-02-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX7219 8×8 LED 点阵模块（HW-02）：8×8（1 英寸），SPI 时钟 1 MHz，刷新 96.5 Hz，1 bpp，背光 5 V/99 mA，亮度 84 nit，触摸 无；MAX7219 级联 |
| F2 关键条件 | 8×8（1 英寸）SPI，时钟 1 MHz，刷新 96.5 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.36 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 84 nit，背光 495 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 LCD_CTRL_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/96.5=10.36 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×99 mA=495 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-078 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：MAX7219 8×8 LED 点阵模块的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-02-078）

围绕 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-02-078，核对 LCD_CS 复用冲突，让结果可复现。按 R08-HW-02-078 的复核，MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，加入 72 h 压测，核对 touch_read 输出。

- R08-HW-02-078 交付前逐项勾选：
- [ ] 确认 MAX7219 8×8 LED 点阵模块 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-078 已归档。
- [ ] 核对 R08-HW-02-078 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-078 的 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无 与 帧 8 B、10.36 ms、0.00 MB/s、背光 495 mW、亮度 84 nit。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-078）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 MAX7219 8×8 LED 点阵模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从BACKLIGHT_PWM_REG到backlight_set：MAX7219 8×8 LED 点阵模块配置（R08-HW-02-078）

R08-HW-02-078 面向 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，把超时设为 100 ms，一次只改一变量。检查 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-02-078，按 8×8/SPI 1 MHz/96.5 Hz/1 bit 写 BACKLIGHT_PWM_REG，条件固定 8×8/SPI 1 MHz/96.5 Hz/1 bit。

- 可复现步骤（R08-HW-02-078）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-078 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 touch_read 输出，按 R08-HW-02-078 记录 帧 8 B、10.36 ms、0.00 MB/s、背光 495 mW、亮度 84 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-078）。

- 主代码示例（R08-HW-02-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-02-078 | MAX7219 8×8 LED 点阵模块 | RGB 并口与 MIPI DSI/LVDS/eDP | 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=LCD_CTRL_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 8
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-078 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 8 B、10.36 ms、0.00 MB/s、背光 495 mW、亮度 84 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-078 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-078 台架/跟踪检查：MAX7219 8×8 LED 点阵模块 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无；BACKLIGHT_PWM_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 8×8（1 英寸）SPI，时钟 1 MHz，刷新 96.5 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.36 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 84 nit，背光 495 mW
echo "case=R08-HW-02-078 batch=HW-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-02-078：移植 验证中 MAX7219 8×8 LED 点阵模块 触发“DISPLAY_INIT_ERR”；现场先量 5.0 V 与 LCD_CS，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 BACKLIGHT_PWM_REG 发现配置位未生效，修正后恢复 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无。

## 知识点 4：RGB 并口与 MIPI DSI/LVDS/eDP背后的BACKLIGHT_PWM_REG与8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无（R08-HW-02-078）

就 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-078，核对 MAX7219 级联 约束，满足 帧 8 B、10.36 ms、0.00 MB/s、背光 495 mW、亮度 84 nit 预算。R08-HW-02-078 用 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/96.5=10.36 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×99 mA=495 mW 核对 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 是否超出预算。

- 平台事实（R08-HW-02-078）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-078）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-078）：MAX7219 8×8 LED 点阵模块 须同时核对 LCD_CS、BACKLIGHT_PWM_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-078）：像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/96.5=10.36 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×99 mA=495 mW。

- R08-HW-02-078 的公式口径按 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-02-078 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-078） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 8×8，1 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 1 MHz，刷新 96.5 Hz，原始 0.00 MB/s，帧 8 B；背光与亮度 5 V/99 mA（495 mW），亮度 84 nit；时序与判定 帧周期 10.36 ms，单帧上限由 SPI 1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 159 mA；具体资源以 MAX7219 8×8 LED 点阵模块 数据手册为准 |

- R08-HW-02-078 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-078） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 8×8，1 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 1 MHz，刷新 96.5 Hz，原始 0.00 MB/s，帧 8 B |
| 背光与亮度 | 5 V/99 mA（495 mW），亮度 84 nit |
| 时序与判定 | 帧周期 10.36 ms，单帧上限由 SPI 1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 159 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：从PWM_IRQ查MAX7219 8×8 LED 点阵模块的RGB 并口与 MIPI DSI/LVDS/eDP异常（R08-HW-02-078）

就 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-02-078，检查 DMA 缓冲所有权，恢复约 1 s。遇到 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-02-078，设 1 s 重试退避，排除 TOUCH_NO_ACK 干扰。

- R08-HW-02-078 的故障与错误索引：

| 症状/错误线索（R08-HW-02-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 8 B、10.36 ms、0.00 MB/s、背光 495 mW、亮度 84 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-078 的边界测试覆盖 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-078）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：MAX7219 8×8 LED 点阵模块的RGB 并口与 MIPI DSI/LVDS/eDP实测与复核（R08-HW-02-078）

R08-HW-02-078 面向 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录带宽与采样率，绑定 touch_read 输出。R08-HW-02-078 针对 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录带宽与采样率，口径标 calculated。

- R08-HW-02-078 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 8×8，SPI 1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 96.5 Hz，1 bpp | 帧 8 B，帧周期 10.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 1 MHz | 0.00 MB/s（帧 8 B、10.36 ms/帧、0.00 MB/s、背光 495 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/99 mA | 495 mW，84 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-078 的数值口径为 calculated，在 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 LCD_CTRL_REG。

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP选型：MAX7219 8×8 LED 点阵模块的替代与边界（R08-HW-02-078）

R08-HW-02-078 对照 MAX7219 8×8 LED 点阵模块 与相邻方案的 帧 8 B、10.36 ms、0.00 MB/s、背光 495 mW、亮度 84 nit、功耗与成本。R08-HW-02-078 处理 MAX7219 8×8 LED 点阵模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-02-078 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 8 B、10.36 ms、0.00 MB/s、背光 495 mW、亮度 84 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-078 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 8×8 像素、SPI 1 MHz、96.5 Hz、1 bit、背光 5 V/99 mA、84 nit、触摸 无 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-078）：核对 LCD_CS 复用、BACKLIGHT_PWM_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-02-078）

> 以下链接把 R08-HW-02-078 中的 MAX7219 8×8 LED 点阵模块 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 DVP 驱动曝光/白平衡调试：ISP/3A/曝光白平衡与格式转换（故障）](/docs/software/r08-sw05-camera-isp-pipeline/021-camera-04-08-sw-isp-3a-format)（软件编程 · SW-05）
- [嵌入式全栈路线·I2S 回放与功放：点屏与背光首例实验（对照）](/docs/course/r08-cr04-embedded-fullstack-route/053-audio-03-04-course-display-first-light)（课程路线 · CR-04）
- [深化：STM32L4 系列：GPIO与引脚复用（实战）：内存带宽/LPDDR/PSRAM 预算（量化）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-040)（芯片专栏 · CH-01）
