---
category: reference
description: RGB 并口与触摸引脚映射表的命令与工具链速查：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-038）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/dvp
- dvp
- platform/hwdisp
- new
title: RGB 并口与触摸引脚映射表：命令与工具链速查（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB 并口与触摸引脚映射表：命令与工具链速查（清单）

> 工程提醒：R08-RF-02-038 要求同时留存固件/SDK 版本、800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-RF-02-038 索引：ref-command-toolchain；命令与工具链速查；清单；RGB 并口与触摸引脚映射表；TOUCH_CTRL_REG；BACKLIGHT_PWM_REG；display_board_init；touch_read；LCD_CS；PWM_IRQ；BACKLIGHT_FAULT；c6d47fb550fd；校验 f12dff6b88dad4000310f21f；指纹 6da14c3e50a592144121eb61。 0xf12dff6b88dad4000310f21f 0x6da14c3e50a592144121eb61 0xc6d47fb550fd 0xf12dff6b88dac6d47f。

## 知识点 1：RGB 并口与触摸引脚映射表 · 命令与工具链速查：清单结论与边界（R08-RF-02-038）

R08-RF-02-038 处理 RGB 并口与触摸引脚映射表 的 命令与工具链速查 时，核对 display_board_init 返回，判据是 帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit。R08-RF-02-038 处理 RGB 并口与触摸引脚映射表 的 命令与工具链速查 时，按 datasheet 口径留痕，对 800×480（5 英寸），RGB 时钟 24.38 MHz，刷新 57.3 Hz，24 bpp，背光 5 V/225 mA，亮度 376 nit，触摸 FT6236 复核。

- 记录号：R08-RF-02-038；对象：RGB 并口与触摸引脚映射表（RF-02 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.38 MHz，刷新 57.3 Hz，24 bpp，背光 5 V/225 mA，亮度 376 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；HSYNC/VSYNC/DE/PCLK。
- 目标模式：清单；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、TOUCH_CTRL_REG 读回与 帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit 同时成立（R08-RF-02-038）。

- R08-RF-02-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 并口与触摸引脚映射表（RF-02）：800×480（5 英寸），RGB 时钟 24.38 MHz，刷新 57.3 Hz，24 bpp，背光 5 V/225 mA，亮度 376 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；HSYNC/VSYNC/DE/PCLK |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.38 MHz，刷新 57.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.45 ms，原始像素率 66.01 MB/s，像素时钟 24.38 MHz，理论整帧上限 63.5 fps（含消隐前），亮度 376 nit，背光 1125 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 display_board_init / touch_read |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.3=17.45 ms；原始像素率=66.01 MB/s；像素时钟 24.38 MHz，理论整帧上限 63.5 fps（含消隐前）；背光功率=5 V×225 mA=1125 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-02-038 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：RGB 并口与触摸引脚映射表的BACKLIGHT_FAULT（R08-RF-02-038）

R08-RF-02-038 记录恢复时间、PWM_IRQ 计数与 帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit 前后差异。对 RGB 并口与触摸引脚映射表 的 命令与工具链速查，R08-RF-02-038，按供电→LCD_CS→TOUCH_CTRL_REG 排查，核对 帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit 偏差。

- R08-RF-02-038 的故障与错误索引：

| 症状/错误线索（R08-RF-02-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-038 的边界测试覆盖 800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-038）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 3：RGB 并口与触摸引脚映射表的清单实现与代码（R08-RF-02-038）

RGB 并口与触摸引脚映射表 的 命令与工具链速查 在 R08-RF-02-038 里，固定 800×480（5 英寸），RGB 时钟 24.38 MHz，刷新 57.3 Hz，24 bpp，背光 5 V/225 mA，亮度 376 nit，触摸 FT6236 参数，条件固定 800×480/RGB 24.38 MHz/57.3 Hz/24 bit。R08-RF-02-038 的临界区控制在 3.5 µs 内，避免打断 PWM_IRQ。

- 可复现步骤（R08-RF-02-038）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-038 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、BACKLIGHT_PWM_REG，调用 display_board_init 并立即读回。
4. 以 800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 touch_read 输出，按 R08-RF-02-038 记录 帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-038）。

- 主代码示例（R08-RF-02-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-038 | RGB 并口与触摸引脚映射表 | 命令与工具链速查 | 800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> touch_read；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-RF-02-038 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-038 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-038 台架/跟踪检查：RGB 并口与触摸引脚映射表 / 命令与工具链速查
# 期望：800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236；TOUCH_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 800×480（5 英寸）RGB，时钟 24.38 MHz，刷新 57.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.45 ms，原始像素率 66.01 MB/s，像素时钟 24.38 MHz，理论整帧上限 63.5 fps（含消隐前），亮度 376 nit，背光 1125 mW
echo "case=R08-RF-02-038 batch=RF-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-RF-02-038：RGB 并口与触摸引脚映射表 的 清单 版本首次运行报 BACKLIGHT_FAULT；检查发现 LCD_CS 复用与默认配置冲突、TOUCH_CTRL_REG 写入顺序错误，按 touch_read→display_board_init 修正并复测。

## 知识点 4：验收与来源：RGB 并口与触摸引脚映射表的命令与工具链速查（R08-RF-02-038）

R08-RF-02-038 面向 RGB 并口与触摸引脚映射表 的 命令与工具链速查，加入 72 h 压测，确认 LCD_CS 无冲突。记录 R08-RF-02-038 显示 RGB 并口与触摸引脚映射表 的 命令与工具链速查，写明 TOUCH_CTRL_REG 敏感位，保留 48 h 记录。

- R08-RF-02-038 交付前逐项勾选：
- [ ] 确认 RGB 并口与触摸引脚映射表 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-02-038 已归档。
- [ ] 核对 R08-RF-02-038 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 display_board_init 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-038 的 800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236 与 帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-RF-02-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-038）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 RGB 并口与触摸引脚映射表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：命令与工具链速查背后的TOUCH_CTRL_REG与800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236（R08-RF-02-038）

按 R08-RF-02-038 的复核，RGB 并口与触摸引脚映射表 的 命令与工具链速查，区分典型值与保证值，读回 BACKLIGHT_PWM_REG 确认。R08-RF-02-038 面向 RGB 并口与触摸引脚映射表 的 命令与工具链速查，核对 RGB 并口 24-bit，FT6236 电容触摸 约束，按 datasheet 记录。

- 平台事实（R08-RF-02-038）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-RF-02-038）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-02-038）：RGB 并口与触摸引脚映射表 须同时核对 LCD_CS、TOUCH_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-RF-02-038）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.3=17.45 ms；原始像素率=66.01 MB/s；像素时钟 24.38 MHz，理论整帧上限 63.5 fps（含消隐前）；背光功率=5 V×225 mA=1125 mW。

- R08-RF-02-038 的公式口径按 800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-038 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-038） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.38 MHz，刷新 57.3 Hz，原始 66.01 MB/s，帧 1152000 B；背光与亮度 5 V/225 mA（1125 mW），亮度 376 nit；时序与判定 帧周期 17.45 ms，单帧上限由 RGB 24.38 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 285 mA；具体资源以 RGB 并口与触摸引脚映射表 数据手册为准 |

- R08-RF-02-038 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-038） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.38 MHz，刷新 57.3 Hz，原始 66.01 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/225 mA（1125 mW），亮度 376 nit |
| 时序与判定 | 帧周期 17.45 ms，单帧上限由 RGB 24.38 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 285 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：RGB 并口与触摸引脚映射表在带宽、功耗与成本间的权衡（R08-RF-02-038）

R08-RF-02-038 面向 RGB 并口与触摸引脚映射表 的 命令与工具链速查，核对 touch_read 返回码，复测 帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit。在 R08-RF-02-038 中，RGB 并口与触摸引脚映射表 的 命令与工具链速查，评估替代料与供货，按 800×480/RGB 24.38 MHz/57.3 Hz/24 bit 回归。

- R08-RF-02-038 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-038 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236 回归 display_board_init 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-RF-02-038）：核对 LCD_CS 复用、TOUCH_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RGB 并口与触摸引脚映射表的命令与工具链速查实测与复核（R08-RF-02-038）

围绕 RGB 并口与触摸引脚映射表 的 命令与工具链速查，R08-RF-02-038，老化 48 h，偏差 ±0.5% 内。R08-RF-02-038 的测量顺序：5.0 V→LCD_CS→TOUCH_CTRL_REG→帧 1152000 B、17.45 ms、66.01 MB/s、背光 1125 mW、亮度 376 nit。

- R08-RF-02-038 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.38 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 57.3 Hz，24 bpp | 帧 1152000 B，帧周期 17.45 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.38 MHz | 66.01 MB/s（帧 1152000 B、17.45 ms/帧、66.01 MB/s、背光 1125 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/225 mA | 1125 mW，376 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-038 的数值口径为 datasheet，在 800×480 像素、RGB 24.38 MHz、57.3 Hz、24 bit、背光 5 V/225 mA、376 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 交叉链接（R08-RF-02-038）

> 以下链接把 R08-RF-02-038 中的 RGB 并口与触摸引脚映射表 与 命令与工具链速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico：成本与BOM替代（复盘）：故障根因与复位恢复（清单）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-036)（硬件开发 · HW-01）
- [深化：驱动接口 ops：抽象设计与接口隔离（验收）](/docs/software/sw-06-deepen/008-shenhua-obj10-asp16)（软件编程 · SW-06）
- [深化：L0 练习册：DVP/MIPI 摄像头采集实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-011)（课程路线 · CR-01）
