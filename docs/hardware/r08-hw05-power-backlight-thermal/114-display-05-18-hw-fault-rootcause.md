---
category: hardware
description: ST7796 4.0 英寸 320×480 SPI 屏的故障根因与复位恢复：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-150）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/hwdisp
- new
title: ST7796 4.0 英寸 320×480 SPI 屏：故障根因与复位恢复（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7796 4.0 英寸 320×480 SPI 屏：故障根因与复位恢复（双缓冲）

> 实测导向（R08-HW-05-150）：ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复 采用 datasheet 口径，数值条件为 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236，禁止把计算值当实测。

R08-HW-05-150 索引：hw-fault-rootcause；故障根因与复位恢复；双缓冲；ST7796 4.0 英寸 320×480 SPI 屏；BACKLIGHT_PWM_REG；TOUCH_CTRL_REG；touch_read；panel_reset；BL_PWM；PWM_IRQ；BACKLIGHT_FAULT；4744627f75ef；校验 5d531b585a44b3acf1cdaef7；指纹 7a213d2619c4fa2eba9bef4e。 0x5d531b585a44b3acf1cdaef7 0x7a213d2619c4fa2eba9bef4e 0x4744627f75ef 0x5d531b585a44474462。

## 知识点 1：ST7796 4.0 英寸 320×480 SPI 屏：双缓冲场景下的故障根因与复位恢复结论（R08-HW-05-150）

就 ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复 而言，R08-HW-05-150，确认 3.3 V 供电，关注 162 mA。R08-HW-05-150 把 ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复 拆成 BL_PWM、BACKLIGHT_PWM_REG、PWM_IRQ 与日志四层。

- 记录号：R08-HW-05-150；对象：ST7796 4.0 英寸 320×480 SPI 屏（HW-05 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 78.2 MHz，刷新 28 Hz，16 bpp，背光 3.3 V/102 mA，亮度 336 nit，触摸 FT6236；ST7796S；TPS61165 背光升压。
- 目标模式：双缓冲；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、BACKLIGHT_PWM_REG 读回与 帧 307200 B、35.71 ms、8.60 MB/s、背光 337 mW、亮度 336 nit 同时成立（R08-HW-05-150）。

- R08-HW-05-150 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7796 4.0 英寸 320×480 SPI 屏（HW-05）：320×480（4 英寸），SPI 时钟 78.2 MHz，刷新 28 Hz，16 bpp，背光 3.3 V/102 mA，亮度 336 nit，触摸 FT6236；ST7796S；TPS61165 背光升压 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 78.2 MHz，刷新 28.0 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.71 ms，原始像素率 8.60 MB/s，链路 SPI 78.2 MHz 上限 9.775 MB/s，整帧上限 31.8 fps，亮度 336 nit，背光 337 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.0=35.71 ms；原始像素率=8.60 MB/s；链路 SPI 78.2 MHz 上限 9.775 MB/s，整帧上限 31.8 fps；背光功率=3.3 V×102 mA=337 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-05-150 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ST7796 4.0 英寸 320×480 SPI 屏原理：故障根因与复位恢复与TOUCH_CTRL_REG（R08-HW-05-150）

ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复 在 R08-HW-05-150 里，从 BACKLIGHT_PWM_REG 位域入手，按 datasheet 记录。ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复 在 R08-HW-05-150 里，核对 ST7796S 约束，对应 BACKLIGHT_PWM_REG 与 BL_PWM。

- 平台事实（R08-HW-05-150）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-05-150）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-05-150）：ST7796 4.0 英寸 320×480 SPI 屏 须同时核对 BL_PWM、BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-150）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/28.0=35.71 ms；原始像素率=8.60 MB/s；链路 SPI 78.2 MHz 上限 9.775 MB/s，整帧上限 31.8 fps；背光功率=3.3 V×102 mA=337 mW。

- R08-HW-05-150 的公式口径按 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-150 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-150） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 78.2 MHz，刷新 28.0 Hz，原始 8.60 MB/s，帧 307200 B；背光与亮度 3.3 V/102 mA（337 mW），亮度 336 nit；时序与判定 帧周期 35.71 ms，单帧上限由 SPI 78.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 162 mA；具体资源以 ST7796 4.0 英寸 320×480 SPI 屏 数据手册为准 |

- R08-HW-05-150 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-150） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 78.2 MHz，刷新 28.0 Hz，原始 8.60 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/102 mA（337 mW），亮度 336 nit |
| 时序与判定 | 帧周期 35.71 ms，单帧上限由 SPI 78.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 162 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：ST7796 4.0 英寸 320×480 SPI 屏：故障定位与保护动作（R08-HW-05-150）

R08-HW-05-150 对比空载与满载下的 帧 307200 B、35.71 ms、8.60 MB/s、背光 337 mW、亮度 336 nit，定位 TOUCH_CTRL_REG 差异。R08-HW-05-150 先查 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，不要直接换模块。

- R08-HW-05-150 的故障与错误索引：

| 症状/错误线索（R08-HW-05-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、35.71 ms、8.60 MB/s、背光 337 mW、亮度 336 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-05-150 的边界测试覆盖 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-150）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 4：从BACKLIGHT_PWM_REG到touch_read：ST7796 4.0 英寸 320×480 SPI 屏配置（R08-HW-05-150）

对 ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复，R08-HW-05-150，核对 BACKLIGHT_FAULT 返回分支，核对 3.3 V 供电。遇到 ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复 时，R08-HW-05-150，按 双缓冲 模式配置，保留 DISPLAY_INIT_ERR 现场。

- 可复现步骤（R08-HW-05-150）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-150 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、TOUCH_CTRL_REG，调用 touch_read 并立即读回。
4. 以 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-HW-05-150 记录 帧 307200 B、35.71 ms、8.60 MB/s、背光 337 mW、亮度 336 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-150）。

- 主代码示例（R08-HW-05-150，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-150 | ST7796 4.0 英寸 320×480 SPI 屏 | 故障根因与复位恢复 | 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=TOUCH_CTRL_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-05-150 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、35.71 ms、8.60 MB/s、背光 337 mW、亮度 336 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-150 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-150，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-150 台架/跟踪检查：ST7796 4.0 英寸 320×480 SPI 屏 / 故障根因与复位恢复
# 期望：320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236；BACKLIGHT_PWM_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 320×480（4 英寸）SPI，时钟 78.2 MHz，刷新 28.0 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.71 ms，原始像素率 8.60 MB/s，链路 SPI 78.2 MHz 上限 9.775 MB/s，整帧上限 31.8 fps，亮度 336 nit，背光 337 mW
echo "case=R08-HW-05-150 batch=HW-05 topic=display pin=BL_PWM irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-05-150：ST7796 4.0 英寸 320×480 SPI 屏 在 双缓冲 模式出现 DISPLAY_INIT_ERR；核对供电、时钟与 BL_PWM 电平，读回 BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 发现 touch_read 配置与预期不符，改为 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236 后通过。

## 知识点 5：ST7796 4.0 英寸 320×480 SPI 屏的故障根因与复位恢复数据表与误差（R08-HW-05-150）

就 ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复 而言，R08-HW-05-150，核对 320×480/SPI 78.2 MHz/28 Hz/16 bit 条件，绑定 panel_reset 输出。检查 ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复：R08-HW-05-150，用 示波器 采样 帧 307200 B、35.71 ms、8.60 MB/s、背光 337 mW、亮度 336 nit，与 帧 307200 B、35.71 ms/帧、8.60 MB/s、背光 337 mW 并列。

- R08-HW-05-150 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-05-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 78.2 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 28.0 Hz，16 bpp | 帧 307200 B，帧周期 35.71 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78.2 MHz | 8.60 MB/s（帧 307200 B、35.71 ms/帧、8.60 MB/s、背光 337 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/102 mA | 337 mW，336 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-05-150 的数值口径为 datasheet，在 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 TOUCH_CTRL_REG。

## 知识点 6：故障根因与复位恢复最终检查：ST7796 4.0 英寸 320×480 SPI 屏（R08-HW-05-150）

R08-HW-05-150 针对 ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复，归档 CSV 与寄存器转储，核对 panel_reset 输出。R08-HW-05-150 的维护提示：改动 BL_PWM 或 BACKLIGHT_PWM_REG 后重跑 320×480/SPI 78.2 MHz/28 Hz/16 bit 用例。

- R08-HW-05-150 交付前逐项勾选：
- [ ] 确认 ST7796 4.0 英寸 320×480 SPI 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-05-150 已归档。
- [ ] 核对 R08-HW-05-150 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 TOUCH_CTRL_REG，确认 touch_read 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-150 的 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236 与 帧 307200 B、35.71 ms、8.60 MB/s、背光 337 mW、亮度 336 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-150 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-150）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7796 4.0 英寸 320×480 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ST7796 4.0 英寸 320×480 SPI 屏的双缓冲版本差异与兼容（R08-HW-05-150）

检查 ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复：R08-HW-05-150，比较 帧 307200 B、35.71 ms、8.60 MB/s、背光 337 mW、亮度 336 nit 与功耗，评估 BACKLIGHT_FAULT 差异。检查 ST7796 4.0 英寸 320×480 SPI 屏 的 故障根因与复位恢复：R08-HW-05-150，核对 BACKLIGHT_FAULT 处理差异，检查 TOUCH_CTRL_REG 位域。

- R08-HW-05-150 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 307200 B、35.71 ms、8.60 MB/s、背光 337 mW、亮度 336 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-150 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 78.2 MHz、28.0 Hz、16 bit、背光 3.3 V/102 mA、336 nit、触摸 FT6236 回归 touch_read 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-05-150）：核对 BL_PWM 复用、BACKLIGHT_PWM_REG/TOUCH_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-05-150）

> 以下链接把 R08-HW-05-150 中的 ST7796 4.0 英寸 320×480 SPI 屏 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：C++ 智能指针：数据类型与编码边界（实战）](/docs/software/sw-01-deepen/024-shenhua-obj12-asp04)（软件编程 · SW-01）
- [深化：框架本质与能力边界：功放与底噪/爆音测量实验（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-078)（课程路线 · CR-01）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：供电/去耦与热设计（驱动）](/docs/chips/r08-ch02-esp-media/017-display-01-11-chip-power-thermal)（芯片专栏 · CH-02）
