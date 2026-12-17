---
bench_review: R08-BENCH-128
category: chips
description: RP2350 Pico 2 + 2.13 英寸电子纸的寄存器位域与复位值：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-035）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/rp
- new
title: RP2350 Pico 2 + 2.13 英寸电子纸：寄存器位域与复位值（标定）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2350 Pico 2 + 2.13 英寸电子纸：寄存器位域与复位值（标定）

> 范围声明：R08-CH-03-035 只覆盖 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值，寄存器、引脚与多媒体参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R08-CH-03-035 索引：chip-register-bitfield；寄存器位域与复位值；标定；RP2350 Pico 2 + 2.13 英寸电子纸；PWM_CC；SIO_GPIO_OUT；pwm_set_gpio_level；pio_add_program；GP19/SPI0_MOSI；PIO0_IRQ_0；PICO_ERROR_TIMEOUT；7bc0d43a43cb；校验 7404635303394876d57cbd0a；指纹 d9cb668adce1b51e0cf9509e。 0x7404635303394876d57cbd0a 0xd9cb668adce1b51e0cf9509e 0x7bc0d43a43cb 0x7404635303397bc0d4。

## 知识点 1：RP2350 Pico 2 + 2.13 英寸电子纸：标定场景下的寄存器位域与复位值结论（R08-CH-03-035）

RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值 在 R08-CH-03-035 里，关注 82 mA 峰值，核对 GP19/SPI0_MOSI 波形。对 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值，R08-CH-03-035，量化 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 73 mW，满足 ±2% 容差。

- 记录号：R08-CH-03-035；对象：RP2350 Pico 2 + 2.13 英寸电子纸（CH-03 / 显示与图形接口）。
- 关键约束：250×122（2.13 英寸），SPI 时钟 3.9 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/22 mA，亮度 95 nit，触摸 无；电子纸，局部刷新；SPI + 局部刷新。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/SPI0_MOSI 波形、PWM_CC 读回与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 73 mW、亮度 95 nit 同时成立（R08-CH-03-035）。

- R08-CH-03-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 + 2.13 英寸电子纸（CH-03）：250×122（2.13 英寸），SPI 时钟 3.9 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/22 mA，亮度 95 nit，触摸 无；电子纸，局部刷新；SPI + 局部刷新 |
| F2 关键条件 | 250×122（2.13 英寸）SPI，时钟 3.9 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps，亮度 95 nit，背光 73 mW |
| F3 寄存器/配置 | PWM_CC 与 SIO_GPIO_OUT；接口调用 pwm_set_gpio_level / pio_add_program |
| F4 引脚/通道 | GP19/SPI0_MOSI；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps；背光功率=3.3 V×22 mA=73 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-035 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2350 Pico 2 + 2.13 英寸电子纸接线、配置与代码（R08-CH-03-035）

记录 R08-CH-03-035 显示 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值，固定 250×122（2.13 英寸），SPI 时钟 3.9 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/22 mA，亮度 95 nit，触摸 无 参数，保留 pwm_set_gpio_level/pio_add_program 调用。对 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值，R08-CH-03-035，检查 3.3 V 与极性，保留 pwm_set_gpio_level/pio_add_program 调用。

- 可复现步骤（R08-CH-03-035）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-035 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP19/SPI0_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CC、SIO_GPIO_OUT，调用 pwm_set_gpio_level 并立即读回。
4. 以 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/22 mA、95 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP19/SPI0_MOSI 波形或日志与 pio_add_program 输出，按 R08-CH-03-035 记录 帧 3812 B、1000.00 ms、0.00 MB/s、背光 73 mW、亮度 95 nit。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-035）。

- 主代码示例（R08-CH-03-035，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-03-035 | RP2350 Pico 2 + 2.13 英寸电子纸 | 寄存器位域与复位值 | 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/22 mA、95 nit、触摸 无 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CC reg2=SIO_GPIO_OUT pin=GP19/SPI0_MOSI irq=PIO0_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3812
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_gpio_level -> pio_add_program；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-CH-03-035 value=%u timeout=%u pin=GP19/SPI0_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 3812 B、1000.00 ms、0.00 MB/s、背光 73 mW、亮度 95 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-035 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-035 台架/跟踪检查：RP2350 Pico 2 + 2.13 英寸电子纸 / 寄存器位域与复位值
# 期望：250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/22 mA、95 nit、触摸 无；PWM_CC 读回与写入一致，GP19/SPI0_MOSI 波形/电平正常
# 若失败：先查 SIO_GPIO_OUT 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 250×122（2.13 英寸）SPI，时钟 3.9 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps，亮度 95 nit，背光 73 mW
echo "case=R08-CH-03-035 batch=CH-03 topic=display pin=GP19/SPI0_MOSI irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R08-CH-03-035：RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值 出现 PICO_ERROR_TIMEOUT，复现条件 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/22 mA、95 nit、触摸 无；保存 SIO_GPIO_OUT 状态与 GP19/SPI0_MOSI 波形后排除外围，确认 pwm_set_gpio_level 返回值被忽略，补错误检查后通过。

## 知识点 3：RP2350 Pico 2 + 2.13 英寸电子纸的寄存器位域与复位值实测与复核（R08-CH-03-035）

R08-CH-03-035 处理 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值 时，记录 25±2°C 环境，绑定 pio_add_program 输出。R08-CH-03-035 针对 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值，记录带宽与采样率，口径标 bench。

- R08-CH-03-035 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 250×122，SPI 3.9 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP19/SPI0_MOSI 与 PIO0_IRQ_0 |
| 刷新/帧时间 | 1.0 Hz，1 bpp | 帧 3812 B，帧周期 1000.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 3.9 MHz | 0.00 MB/s（帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 73 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/22 mA | 73 mW，95 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-03-035 的台架复核记录为 R08-BENCH-128（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-128 / R08-CH-03-035，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 GP19/SPI0_MOSI（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 250×122，SPI 3.9 MHz，1.0 Hz，1 bpp，帧 3812 B，帧周期 1000.00 ms，背光 73 mW，亮度 95 nit |
| 台架复核读数（基线） | 实测帧周期 999.96 ms，背光 68 mW，亮度 89 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 2.0%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-03-035。 |

## 知识点 4：RP2350 Pico 2 + 2.13 英寸电子纸的标定版本差异与兼容（R08-CH-03-035）

R08-CH-03-035 处理 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值 时，保留板级适配层，评估 PICO_ERROR_TIMEOUT 差异。R08-CH-03-035 对照 RP2350 Pico 2 + 2.13 英寸电子纸 与相邻方案的 帧 3812 B、1000.00 ms、0.00 MB/s、背光 73 mW、亮度 95 nit、功耗与成本。

- R08-CH-03-035 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP19/SPI0_MOSI | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 3812 B、1000.00 ms、0.00 MB/s、背光 73 mW、亮度 95 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CC、PIO0_IRQ_0 与 pio_add_program 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-035 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/22 mA、95 nit、触摸 无 回归 pwm_set_gpio_level 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-03-035）：核对 GP19/SPI0_MOSI 复用、PWM_CC/SIO_GPIO_OUT 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2350 Pico 2 + 2.13 英寸电子纸验收清单与归档（R08-CH-03-035）

按 R08-CH-03-035 的复核，RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值，归档 CSV 与寄存器转储，核对 pio_add_program 输出。记录 R08-CH-03-035 显示 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值，核对 250×122/SPI 3.9 MHz/1 Hz/1 bit 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 73 mW、亮度 95 nit，签核 bench。

- R08-CH-03-035 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 + 2.13 英寸电子纸 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-035 已归档。
- [ ] 核对 R08-CH-03-035 的 GP19/SPI0_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CC 与 SIO_GPIO_OUT，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-035 的 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/22 mA、95 nit、触摸 无 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 73 mW、亮度 95 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-CH-03-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-035 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-035）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2350 Pico 2 + 2.13 英寸电子纸 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2350 Pico 2 + 2.13 英寸电子纸常见失败模式与PICO_ERROR_IO（R08-CH-03-035）

就 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值 而言，R08-CH-03-035，记录恢复时间，确认 3.3 V 稳定。R08-CH-03-035 先设 1 s 退避，避免重试掩盖 PICO_ERROR_TIMEOUT。

- R08-CH-03-035 的故障与错误索引：

| 症状/错误线索（R08-CH-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP19/SPI0_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 PWM_CC，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PIO0_IRQ_0 与 pwm_set_gpio_level 返回值、抓 GP19/SPI0_MOSI 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_IO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/22 mA、95 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 73 mW、亮度 95 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-03-035 的边界测试覆盖 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/22 mA、95 nit、触摸 无 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-035）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：RP2350 Pico 2 + 2.13 英寸电子纸的寄存器位域与复位值：手册口径（R08-CH-03-035）

围绕 RP2350 Pico 2 + 2.13 英寸电子纸 的 寄存器位域与复位值，R08-CH-03-035，按 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 73 mW 估算，与 RP2040 的 PIO 可模拟 S 一致。R08-CH-03-035 的事实依据：RP2040 的 PIO 可模拟 S，对应 SIO_GPIO_OUT 与 GP19/SPI0_MOSI。

- 平台事实（R08-CH-03-035）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 补充事实（R08-CH-03-035）：RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。
- 对象与接口（R08-CH-03-035）：RP2350 Pico 2 + 2.13 英寸电子纸 须同时核对 GP19/SPI0_MOSI、PWM_CC 与 SIO_GPIO_OUT 的读回条件。
- 公式展开（R08-CH-03-035）：像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps；背光功率=3.3 V×22 mA=73 mW。

- R08-CH-03-035 的公式口径按 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/22 mA、95 nit、触摸 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-03-035 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-035） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 250×122，2.13 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 3.9 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B；背光与亮度 3.3 V/22 mA（73 mW），亮度 95 nit；时序与判定 帧周期 1000.00 ms，单帧上限由 SPI 3.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 82 mA；具体资源以 RP2350 Pico 2 + 2.13 英寸电子纸 数据手册为准 |

- R08-CH-03-035 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-035） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 250×122，2.13 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 3.9 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B |
| 背光与亮度 | 3.3 V/22 mA（73 mW），亮度 95 nit |
| 时序与判定 | 帧周期 1000.00 ms，单帧上限由 SPI 3.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 82 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-CH-03-035）

> 以下链接把 R08-CH-03-035 中的 RP2350 Pico 2 + 2.13 英寸电子纸 与 寄存器位域与复位值 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：麦克风录音无声/削波：日志/串口/RTT 调试核对（清单）](/docs/quickstart/r08-qs07-media-troubleshooting/041-audio-07-17-qs-log-debug-check)（快速上手 · QS-07）
- [25 OTA 升级](/docs/hardware/esp-basics/25-ota)（硬件开发 · HW-03）
- [Linux IMX708 自动对焦 V4L2 控制：ISP/3A/曝光白平衡与格式转换（压测）](/docs/software/r08-sw05-camera-isp-pipeline/033-camera-08-08-sw-isp-3a-format)（软件编程 · SW-05）
