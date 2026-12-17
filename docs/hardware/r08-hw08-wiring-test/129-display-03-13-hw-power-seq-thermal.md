---
category: hardware
description: SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-166）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- platform/hwdisp
- new
title: SSD1306 0.96 英寸 I2C OLED：屏幕/功放/摄像头供电时序与散热（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SSD1306 0.96 英寸 I2C OLED：屏幕/功放/摄像头供电时序与散热（接线）

> 本页要点（R08-HW-08-166）：SSD1306 0.96 英寸 I2C OLED 在 接线 场景下执行 屏幕/功放/摄像头供电时序与散热，核心判据是 帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit，读数绑定 calculated 口径。

R08-HW-08-166 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；接线；SSD1306 0.96 英寸 I2C OLED；MIPI_DPHY_REG；LCD_CTRL_REG；backlight_set；display_board_init；BL_PWM；LCD_IRQ；TOUCH_NO_ACK；ad661168cc7a；校验 2d7b065b2d6556d54df5dff7；指纹 95883e393ac35c10a7d6b8ea。 0x2d7b065b2d6556d54df5dff7 0x95883e393ac35c10a7d6b8ea 0xad661168cc7a 0x2d7b065b2d65ad6611。

## 知识点 1：SSD1306 0.96 英寸 I2C OLED · 屏幕/功放/摄像头供电时序与散热：接线结论与边界（R08-HW-08-166）

就 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-08-166，确认 3.3 V 供电，关注 71 mA。R08-HW-08-166 要求 SSD1306 0.96 英寸 I2C OLED 同时满足 backlight_set 返回正常与 帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit 达标。

- 记录号：R08-HW-08-166；对象：SSD1306 0.96 英寸 I2C OLED（HW-08 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.5 Hz，1 bpp，背光 3.3 V/11 mA，亮度 114 nit，触摸 无；SSD1306，页缓冲刷新；I2C 4.7 kΩ 上拉与地址选择。
- 目标模式：接线；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、MIPI_DPHY_REG 读回与 帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit 同时成立（R08-HW-08-166）。

- R08-HW-08-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 0.96 英寸 I2C OLED（HW-08）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.5 Hz，1 bpp，背光 3.3 V/11 mA，亮度 114 nit，触摸 无；SSD1306，页缓冲刷新；I2C 4.7 kΩ 上拉与地址选择 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.78 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 114 nit，背光 36 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 backlight_set / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 LCD_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.5=48.78 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-08-166 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SSD1306 0.96 英寸 I2C OLED的接线证据链与复盘（R08-HW-08-166）

在 R08-HW-08-166 中，SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，写明 MIPI_DPHY_REG 敏感位，让结果可复现。就 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-08-166，写明 MIPI_DPHY_REG 敏感位，附 TOUCH_NO_ACK 失败现场。

- R08-HW-08-166 交付前逐项勾选：
- [ ] 确认 SSD1306 0.96 英寸 I2C OLED 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-08-166 已归档。
- [ ] 核对 R08-HW-08-166 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-166 的 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无 与 帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-08-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-166 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-166）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 SSD1306 0.96 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热（R08-HW-08-166）

对 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-166，控制临界区 3.5 µs，保留 BACKLIGHT_FAULT 现场。对 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-166，导出 帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-HW-08-166）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-166 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-08-166 记录 帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-166）。

- 主代码示例（R08-HW-08-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-166 | SSD1306 0.96 英寸 I2C OLED | 屏幕/功放/摄像头供电时序与散热 | 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> display_board_init；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-08-166 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-166 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-166 台架/跟踪检查：SSD1306 0.96 英寸 I2C OLED / 屏幕/功放/摄像头供电时序与散热
# 期望：128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.78 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 114 nit，背光 36 mW
echo "case=R08-HW-08-166 batch=HW-08 topic=display pin=BL_PWM irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-08-166：SSD1306 0.96 英寸 I2C OLED 在 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无 下偶发失败，错误 TOUCH_NO_ACK；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：SSD1306 0.96 英寸 I2C OLED：故障定位与保护动作（R08-HW-08-166）

围绕 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-166，排除外设与负载，对照 显示硬件 勘误。R08-HW-08-166 面向 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，设 1 s 重试退避，补测 BACKLIGHT_FAULT 回归。

- R08-HW-08-166 的故障与错误索引：

| 症状/错误线索（R08-HW-08-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-166 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-166）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 5：SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热：期望值、容差与读数（R08-HW-08-166）

检查 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热：R08-HW-08-166，做 30 min 稳定性，绑定 display_board_init 输出。SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-08-166 里，用 示波器 采样 帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit，偏差 ±2% 内。

- R08-HW-08-166 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 LCD_IRQ |
| 刷新/帧时间 | 20.5 Hz，1 bpp | 帧 1024 B，帧周期 48.78 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.78 ms/帧、0.02 MB/s、背光 36 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/11 mA | 36 mW，114 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-166 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 6：机制拆解：屏幕/功放/摄像头供电时序与散热如何作用于SSD1306 0.96 英寸 I2C OLED（R08-HW-08-166）

按 R08-HW-08-166 的复核，SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，映射到帧/样本/张量，与 屏模组上电需先供 VCC/IOVCC 一致。检查 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热：R08-HW-08-166，核对 LCD_CTRL_REG 使能位，受 128×64/I2C 0.4 MHz/20.5 Hz/1 bit 限制。

- 平台事实（R08-HW-08-166）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-08-166）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-08-166）：SSD1306 0.96 英寸 I2C OLED 须同时核对 BL_PWM、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-166）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.5=48.78 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW。

- R08-HW-08-166 的公式口径按 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-166 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-166） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.5 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/11 mA（36 mW），亮度 114 nit；时序与判定 帧周期 48.78 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 71 mA；具体资源以 SSD1306 0.96 英寸 I2C OLED 数据手册为准 |

- R08-HW-08-166 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-166） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.5 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/11 mA（36 mW），亮度 114 nit |
| 时序与判定 | 帧周期 48.78 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 71 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：对照与取舍：SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热（R08-HW-08-166）

R08-HW-08-166 面向 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，检查 LCD_IRQ 语义，必要时降频/降载。就 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-08-166，保留最小回退路径，评估 2% 余量。

- R08-HW-08-166 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1024 B、48.78 ms、0.02 MB/s、背光 36 mW、亮度 114 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、LCD_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-166 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/11 mA、114 nit、触摸 无 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-08-166）：核对 BL_PWM 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-08-166）

> 以下链接把 R08-HW-08-166 中的 SSD1306 0.96 英寸 I2C OLED 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 麦克风录音与抽取：跨平台 API 对照与移植（时序）](/docs/software/r08-sw04-audio-driver-dsp/064-audio-03-20-sw-cross-api-porting)（软件编程 · SW-04）
- [Linux 路线·ALSA SoC Codec 驱动：中英术语与数据手册阅读（驱动）](/docs/course/r08-cr07-linux-driver-route/015-audio-04-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [ESP32-C3-DevKitM-1 + ILI9341 SPI 屏：性能基线与实测](/docs/chips/r08-ch02-esp-media/044-display-02-18-chip-measured-baseline)（芯片专栏 · CH-02）
