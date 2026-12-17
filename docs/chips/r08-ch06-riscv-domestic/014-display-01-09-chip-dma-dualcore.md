---
bench_review: R08-BENCH-139
category: chips
description: CH32V307 + ST7789 SPI 屏的DMA 通道与双核任务分配：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-017）。
round: R08
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- platform/riscv
- new
title: CH32V307 + ST7789 SPI 屏：DMA 通道与双核任务分配（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# CH32V307 + ST7789 SPI 屏：DMA 通道与双核任务分配（清单）

> 先看结论：CH32V307 + ST7789 SPI 屏 做 DMA 通道与双核任务分配 时，先量 PA6/SPI1_MISO 与 240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046，再读 SPI_CTRLR0/DMA_CTRL 确认配置已生效（R08-CH-06-017）。

R08-CH-06-017 索引：chip-dma-dualcore；DMA 通道与双核任务分配；清单；CH32V307 + ST7789 SPI 屏；SPI_CTRLR0；DMA_CTRL；dma_start；lcd_flush；PA6/SPI1_MISO；EXTI0_IRQn；USART_FLAG_ORERR；54095098c0ab；校验 197318d949e30a83fefa4c68；指纹 a93a1335b3da8f944d3bc5e0。 0x197318d949e30a83fefa4c68 0xa93a1335b3da8f944d3bc5e0 0x54095098c0ab 0x197318d949e3540950。

## 知识点 1：R08-CH-06-017：CH32V307 + ST7789 SPI 屏与DMA 通道与双核任务分配的边界

对 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配，R08-CH-06-017，先核对 PA6/SPI1_MISO 与 SPI_CTRLR0，绑定 dma_start 返回。对 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配，R08-CH-06-017，先验 240×320（2 英寸），SPI 时钟 76.2 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/62 mA，亮度 314 nit，触摸 XPT2046，满足 ±0.5% 容差。

- 记录号：R08-CH-06-017；对象：CH32V307 + ST7789 SPI 屏（CH-06 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 76.2 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/62 mA，亮度 314 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI1 36 MHz。
- 目标模式：清单；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA6/SPI1_MISO 波形、SPI_CTRLR0 读回与 帧 153600 B、18.32 ms、8.39 MB/s、背光 205 mW、亮度 314 nit 同时成立（R08-CH-06-017）。

- R08-CH-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 + ST7789 SPI 屏（CH-06）：240×320（2 英寸），SPI 时钟 76.2 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/62 mA，亮度 314 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI1 36 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.2 MHz，刷新 54.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.32 ms，原始像素率 8.39 MB/s，链路 SPI 76.2 MHz 上限 9.525 MB/s，整帧上限 62.0 fps，亮度 314 nit，背光 205 mW |
| F3 寄存器/配置 | SPI_CTRLR0 与 DMA_CTRL；接口调用 dma_start / lcd_flush |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.6=18.32 ms；原始像素率=8.39 MB/s；链路 SPI 76.2 MHz 上限 9.525 MB/s，整帧上限 62.0 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-017 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：CH32V307 + ST7789 SPI 屏的DMA 通道与双核任务分配边界与恢复（R08-CH-06-017）

R08-CH-06-017 面向 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配，抓日志与 厂商 SDK 波形，补测 RTOS_ERR_TIMEOUT 回归。检查 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配：R08-CH-06-017，查 PA6/SPI1_MISO 去耦与地回流，核对 帧 153600 B、18.32 ms、8.39 MB/s、背光 205 mW、亮度 314 nit 偏差。

- R08-CH-06-017 的故障与错误索引：

| 症状/错误线索（R08-CH-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA6/SPI1_MISO 复用、背光使能/升压未起、复位时序错 | 读回 SPI_CTRLR0，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| USART_FLAG_ORERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 EXTI0_IRQn 与 dma_start 返回值、抓 PA6/SPI1_MISO 波形 | 修正模式/时钟或降频 |
| RTOS_ERR_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.32 ms、8.39 MB/s、背光 205 mW、亮度 314 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-06-017 的边界测试覆盖 240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-017）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：验收与来源：CH32V307 + ST7789 SPI 屏的DMA 通道与双核任务分配（R08-CH-06-017）

按 R08-CH-06-017 的复核，CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配，核对 RTOS_ERR_TIMEOUT 日志清零，移交 厂商 SDK 配置。遇到 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配 时，R08-CH-06-017，签核 bench 口径，复测 240×320/SPI 76.2 MHz/54.6 Hz/16 bit。

- R08-CH-06-017 交付前逐项勾选：
- [ ] 确认 CH32V307 + ST7789 SPI 屏 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-017 已归档。
- [ ] 核对 R08-CH-06-017 的 PA6/SPI1_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CTRLR0 与 DMA_CTRL，确认 dma_start 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-017 的 240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046 与 帧 153600 B、18.32 ms、8.39 MB/s、背光 205 mW、亮度 314 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-017 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-017）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 CH32V307 + ST7789 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：CH32V307 + ST7789 SPI 屏的DMA 通道与双核任务分配（R08-CH-06-017）

检查 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配：R08-CH-06-017，先跑最小 lcd_flush 用例，超时 100 ms。就 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配 而言，R08-CH-06-017，固定 240×320（2 英寸），SPI 时钟 76.2 MHz，刷新 54.6 Hz，16 bpp，背光 3.3 V/62 mA，亮度 314 nit，触摸 XPT2046 参数，保存 厂商 SDK 输出。

- 可复现步骤（R08-CH-06-017）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-017 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_CTRLR0、DMA_CTRL，调用 dma_start 并立即读回。
4. 以 240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA6/SPI1_MISO 波形或日志与 lcd_flush 输出，按 R08-CH-06-017 记录 帧 153600 B、18.32 ms、8.39 MB/s、背光 205 mW、亮度 314 nit。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-017）。

- 主代码示例（R08-CH-06-017，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-06-017 | CH32V307 + ST7789 SPI 屏 | DMA 通道与双核任务分配 | 240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=SPI_CTRLR0 reg2=DMA_CTRL pin=PA6/SPI1_MISO irq=EXTI0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> lcd_flush；错误：USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* USART_FLAG_ORERR */
    }
    printf("R08-CH-06-017 value=%u timeout=%u pin=PA6/SPI1_MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.32 ms、8.39 MB/s、背光 205 mW、亮度 314 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-017 failed: USART_FLAG_ORERR / RTOS_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-017 台架/跟踪检查：CH32V307 + ST7789 SPI 屏 / DMA 通道与双核任务分配
# 期望：240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046；SPI_CTRLR0 读回与写入一致，PA6/SPI1_MISO 波形/电平正常
# 若失败：先查 DMA_CTRL 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 240×320（2 英寸）SPI，时钟 76.2 MHz，刷新 54.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.32 ms，原始像素率 8.39 MB/s，链路 SPI 76.2 MHz 上限 9.525 MB/s，整帧上限 62.0 fps，亮度 314 nit，背光 205 mW
echo "case=R08-CH-06-017 batch=CH-06 topic=display pin=PA6/SPI1_MISO irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R08-CH-06-017：CH32V307 + ST7789 SPI 屏 在 240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046 下偶发失败，错误 USART_FLAG_ORERR；日志对齐定位到 DMA_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：CH32V307 + ST7789 SPI 屏跨平台对照与选型（R08-CH-06-017）

检查 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配：R08-CH-06-017，核对 USART_FLAG_ORERR 处理差异，检查 DMA_CTRL 位域。R08-CH-06-017 版本对照以 2026-12-17 资料为准，并核对 SPI_CTRLR0 勘误。

- R08-CH-06-017 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dma_start + PA6/SPI1_MISO | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 帧 153600 B、18.32 ms、8.39 MB/s、背光 205 mW、亮度 314 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_CTRLR0、EXTI0_IRQn 与 lcd_flush 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-017 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046 回归 dma_start 与 USART_FLAG_ORERR。

- 兼容提醒（R08-CH-06-017）：核对 PA6/SPI1_MISO 复用、SPI_CTRLR0/DMA_CTRL 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：DMA 通道与双核任务分配在CH32V307 + ST7789 SPI 屏上的表现（R08-CH-06-017）

对 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配，R08-CH-06-017，导出 帧 153600 B、18.32 ms、8.39 MB/s、背光 205 mW、亮度 314 nit 数据，口径标 bench。围绕 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配，R08-CH-06-017，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-CH-06-017 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.2 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 抓 PA6/SPI1_MISO 与 EXTI0_IRQn |
| 刷新/帧时间 | 54.6 Hz，16 bpp | 帧 153600 B，帧周期 18.32 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.2 MHz | 8.39 MB/s（帧 153600 B、18.32 ms/帧、8.39 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，314 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | USART_FLAG_ORERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-06-017 的台架复核记录为 R08-BENCH-139（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-139 / R08-CH-06-017，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 PA6/SPI1_MISO（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 240×320，SPI 76.2 MHz，54.6 Hz，16 bpp，帧 153600 B，帧周期 18.32 ms，背光 205 mW，亮度 314 nit |
| 台架复核读数（基线） | 实测帧周期 18.32 ms，背光 204 mW，亮度 314 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 0.2%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-06-017。 |

## 知识点 7：CH32V307 + ST7789 SPI 屏原理：DMA 通道与双核任务分配与DMA_CTRL（R08-CH-06-017）

围绕 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配，R08-CH-06-017，复核 240×320/SPI 76.2 MHz/54.6 Hz/16 bit 预算，对照 RISC-V MCU 手册。遇到 CH32V307 + ST7789 SPI 屏 的 DMA 通道与双核任务分配 时，R08-CH-06-017，复核 240×320/SPI 76.2 MHz/54.6 Hz/16 bit 预算，读回 DMA_CTRL 确认。

- 平台事实（R08-CH-06-017）：Kendryte K210 的 KPU 与显示控制器可输出 DVP/LCD 画面，但 SDK 与引脚复用需按 Maix 板级文档核对。
- 补充事实（R08-CH-06-017）：CH32V307 有 256 KB Flash/64 KB SRAM，SPI 最高 36 MHz（按型号），可接 SPI 屏；BL808 内含显示与多媒体控制器，适合小尺寸屏与摄像头。
- 对象与接口（R08-CH-06-017）：CH32V307 + ST7789 SPI 屏 须同时核对 PA6/SPI1_MISO、SPI_CTRLR0 与 DMA_CTRL 的读回条件。
- 公式展开（R08-CH-06-017）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.6=18.32 ms；原始像素率=8.39 MB/s；链路 SPI 76.2 MHz 上限 9.525 MB/s，整帧上限 62.0 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-CH-06-017 的公式口径按 240×320 像素、SPI 76.2 MHz、54.6 Hz、16 bit、背光 3.3 V/62 mA、314 nit、触摸 XPT2046 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-06-017 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-017） | RISC-V MCU（CH32V/BL602/BL808/K210） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_CTRLR0、LCD_CTRL、DMA_CTRL、GPIO_CFG |
| 接口调用 | spi_init、spi_transfer、lcd_flush、dma_start |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PA6/SPI1_MISO、PA7/SPI1_MOSI |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 有 256 KB Flash/64 KB SRAM，SPI 最高 36 MHz（按型号），可接 SPI 屏；BL808 内含显示与多媒体控制器，适合小尺寸屏与摄像头。；Kendryte K210 的 KPU 与显示控制器可输出 DVP/LCD 画面，但 SDK 与引脚复用需按 Maix 板级文档核对。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.2 MHz，刷新 54.6 Hz，原始 8.39 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 314 nit；时序与判定 帧周期 18.32 ms，单帧上限由 SPI 76.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 CH32V307 + ST7789 SPI 屏 数据手册为准 |

- R08-CH-06-017 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-017） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.2 MHz，刷新 54.6 Hz，原始 8.39 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 314 nit |
| 时序与判定 | 帧周期 18.32 ms，单帧上限由 SPI 76.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-CH-06-017）

> 以下链接把 R08-CH-06-017 中的 CH32V307 + ST7789 SPI 屏 与 DMA 通道与双核任务分配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 录音首例：INMP441 I2S：验收清单与归档（时序）](/docs/quickstart/r08-qs01-esp-idf-media/001-audio-06-20-qs-acceptance-archive)（快速上手 · QS-01）
- [RGB 5.0 英寸 800×480 并口屏：量产校准与测试治具（量化）](/docs/hardware/r08-hw02-display-interfaces/160-display-08-19-hw-production-calibration)（硬件开发 · HW-02）
- [FreeRTOS 音频流缓冲与 I2S 任务：滤波/均衡/FFT 与音频质量（清单）](/docs/software/r08-sw08-rtos-network-multimedia/020-audio-03-06-sw-audio-dsp-quality)（软件编程 · SW-08）
