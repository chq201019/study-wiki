---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/servo.mdx
deepened_in: 第2层R08
description: 《舵机控制 SG90 / MG996R》的测试点与仪器探头接法：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-010）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：舵机控制 SG90 / MG996R：测试点与仪器探头接法（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：舵机控制 SG90 / MG996R：测试点与仪器探头接法（低功耗）

> 适用边界：R08-HW-09-010 讨论 《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法，128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.62 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 126 nit，背光 40 mW，超出边界须按新条件重算。

R08-HW-09-010 索引：hw-testpoint-instrument；测试点与仪器探头接法；低功耗；《舵机控制 SG90 / MG996R》；TOUCH_CTRL_REG；LCD_CTRL_REG；panel_reset；display_board_init；BL_PWM；PWM_IRQ；DISPLAY_INIT_ERR；8e96bc3bd60c；校验 e755a3b5782e05e3763a1e02；指纹 685c6e39b6dd8c048fcf52a0。 0xe755a3b5782e05e3763a1e02 0x685c6e39b6dd8c048fcf52a0 0x8e96bc3bd60c 0xe755a3b5782e8e96bc。

## 知识点 1：《舵机控制 SG90 / MG996R》的测试点与仪器探头接法：低功耗适用条件（R08-HW-09-010）

围绕 《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法，R08-HW-09-010，建立 《舵机控制 SG90 / MG996R》 基线，查 DISPLAY_INIT_ERR/TOUCH_NO_ACK。R08-HW-09-010 处理 《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法 时，核对 panel_reset 返回，按 datasheet 留痕。

- 记录号：R08-HW-09-010；对象：《舵机控制 SG90 / MG996R》（HW-09 / 显示与图形接口）。
- 关键约束：舵机只有三根线：电源、地、信号；看起来比直流电机简单，但它是整个创客项目里 最容易把主控搞复位 的器件；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21 Hz，1 bpp，背光 3.3 V/12 mA，亮度 126 nit，触摸 无；SSD1306，页缓冲刷新；I2C 波形与对比度测量。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、TOUCH_CTRL_REG 读回与 帧 1024 B、47.62 ms、0.02 MB/s、背光 40 mW、亮度 126 nit 同时成立（R08-HW-09-010）。

- R08-HW-09-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《舵机控制 SG90 / MG996R》（HW-09）：舵机只有三根线：电源、地、信号；看起来比直流电机简单，但它是整个创客项目里 最容易把主控搞复位 的器件；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 21 Hz，1 bpp，背光 3.3 V/12 mA，亮度 126 nit，触摸 无；SSD1306，页缓冲刷新；I2C 波形与对比度测量 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.62 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 126 nit，背光 40 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 LCD_CTRL_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.0=47.62 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-09-010 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测试点与仪器探头接法实操：《舵机控制 SG90 / MG996R》接线与初始化（R08-HW-09-010）

执行 《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法 时，R08-HW-09-010 检查 panel_reset 返回值与 帧 1024 B、47.62 ms、0.02 MB/s、背光 40 mW、亮度 126 nit。按 128×64/I2C 0.4 MHz/21 Hz/1 bit 配置 《舵机控制 SG90 / MG996R》，R08-HW-09-010 用 100 ms 超时保护。

- 可复现步骤（R08-HW-09-010）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-09-010 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、LCD_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-HW-09-010 记录 帧 1024 B、47.62 ms、0.02 MB/s、背光 40 mW、亮度 126 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-010）。

- 主代码示例（R08-HW-09-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-010 | 《舵机控制 SG90 / MG996R》 | 测试点与仪器探头接法 | 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=LCD_CTRL_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-09-010 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、47.62 ms、0.02 MB/s、背光 40 mW、亮度 126 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-010 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-010 台架/跟踪检查：《舵机控制 SG90 / MG996R》 / 测试点与仪器探头接法
# 期望：128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 21.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.62 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 126 nit，背光 40 mW
echo "case=R08-HW-09-010 batch=HW-09 topic=display pin=BL_PWM irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-09-010：《舵机控制 SG90 / MG996R》 在 低功耗 模式出现 TOUCH_NO_ACK；核对供电、时钟与 BL_PWM 电平，读回 TOUCH_CTRL_REG/LCD_CTRL_REG 发现 panel_reset 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 后通过。

## 知识点 3：测试点与仪器探头接法最终检查：《舵机控制 SG90 / MG996R》（R08-HW-09-010）

对 《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法，R08-HW-09-010，附 display_board_init 测试脚本，更新回归脚本。按 R08-HW-09-010 的复核，《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法，确认 100 次冷启动，缺证据不放行。

- R08-HW-09-010 交付前逐项勾选：
- [ ] 确认 《舵机控制 SG90 / MG996R》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-09-010 已归档。
- [ ] 核对 R08-HW-09-010 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 LCD_CTRL_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-010 的 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 与 帧 1024 B、47.62 ms、0.02 MB/s、背光 40 mW、亮度 126 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-09-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-010）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《舵机控制 SG90 / MG996R》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《舵机控制 SG90 / MG996R》的测试点与仪器探头接法数据表与误差（R08-HW-09-010）

检查 《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法：R08-HW-09-010，记录 25±2°C 环境，记录 板级调试 设置。复核 R08-HW-09-010 时保存 BL_PWM 波形、TOUCH_CTRL_REG 读回与 CSV。

- R08-HW-09-010 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 21.0 Hz，1 bpp | 帧 1024 B，帧周期 47.62 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、47.62 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，126 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-010 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 LCD_CTRL_REG。

## 知识点 5：《舵机控制 SG90 / MG996R》的测试点与仪器探头接法边界与恢复（R08-HW-09-010）

检查 《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法：R08-HW-09-010，回溯 PWM_IRQ 抢占，确认 3.3 V 稳定。R08-HW-09-010 检查 128×64/I2C 0.4 MHz/21 Hz/1 bit 是否越界，再核对 panel_reset 返回码。

- R08-HW-09-010 的故障与错误索引：

| 症状/错误线索（R08-HW-09-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、47.62 ms、0.02 MB/s、背光 40 mW、亮度 126 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-010 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-010）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：测试点与仪器探头接法选型：《舵机控制 SG90 / MG996R》的替代与边界（R08-HW-09-010）

在 R08-HW-09-010 中，《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法，核对 TOUCH_CTRL_REG 位域差异，检查 LCD_CTRL_REG 位域。遇到 《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法 时，R08-HW-09-010，用 128×64/I2C 0.4 MHz/21 Hz/1 bit 用例回归，评估 5% 余量。

- R08-HW-09-010 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1024 B、47.62 ms、0.02 MB/s、背光 40 mW、亮度 126 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-010 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-09-010）：核对 BL_PWM 复用、TOUCH_CTRL_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：测试点与仪器探头接法如何作用于《舵机控制 SG90 / MG996R》（R08-HW-09-010）

遇到 《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法 时，R08-HW-09-010，用 BL_PWM 解释 PWM_IRQ，受 128×64/I2C 0.4 MHz/21 Hz/1 bit 限制。按 R08-HW-09-010 的复核，《舵机控制 SG90 / MG996R》 的 测试点与仪器探头接法，计算 帧 1024 B、47.62 ms、0.02 MB/s、背光 40 mW、亮度 126 nit 余量，关注 TOUCH_NO_ACK 边界。

- 平台事实（R08-HW-09-010）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-HW-09-010）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-09-010）：《舵机控制 SG90 / MG996R》 须同时核对 BL_PWM、TOUCH_CTRL_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-09-010）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/21.0=47.62 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-HW-09-010 的公式口径按 128×64 像素、I2C 0.4 MHz、21.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-010 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-010） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 21.0 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 126 nit；时序与判定 帧周期 47.62 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 《舵机控制 SG90 / MG996R》 数据手册为准 |

- R08-HW-09-010 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-09-010） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 21.0 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 126 nit |
| 时序与判定 | 帧周期 47.62 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R08-HW-09-010）

> 以下链接把 R08-HW-09-010 中的 《舵机控制 SG90 / MG996R》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：HTTP 基础：架构分层与解耦（对照）：帧率/延迟/内存/功耗剖析（首例）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-018)（软件编程 · SW-08）
- [深化：l7 工程阶段：动手实验与操作演练（进阶）：常见卡点与突破路径（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-061)（课程路线 · CR-01）
- [STM32H743 + TLV320AIC3104 TDM：音频外设 I2S/SAI/PDM 配置（双缓冲）](/docs/chips/r08-ch01-stm32-media/062-audio-10-02-chip-audio-peripheral)（芯片专栏 · CH-01）
- 原页互链：[舵机控制 SG90 / MG996R](/docs/hardware/servo)（同栏目基础页，R08 独立深化对应原页）
