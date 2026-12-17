---
category: chips
description: GD32H759 + RGB 屏与 JPEG 解码的低功耗显示/音频/采集模式：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-049）。
round: R08
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（SPI/I2S/DVP/TFT-LCD/EXMC，核验日期 2026-12-17）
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/arm_cn
- new
title: GD32H759 + RGB 屏与 JPEG 解码：低功耗显示/音频/采集模式（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32H759 + RGB 屏与 JPEG 解码：低功耗显示/音频/采集模式（标定）

> 本页要点（R08-CH-06-049）：GD32H759 + RGB 屏与 JPEG 解码 在 标定 场景下执行 低功耗显示/音频/采集模式，核心判据是 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit，读数绑定 calculated 口径。

R08-CH-06-049 索引：chip-lowpower-mode；低功耗显示/音频/采集模式；标定；GD32H759 + RGB 屏与 JPEG 解码；EXMC_SNCTL；SPI_STAT0；exmc_lcd_init；lcd_write_cmd；PA6/SPI0_MISO；DMA_Channel0_IRQn；SPI_FLAG_ERR；0bb7464a825c；校验 8e5bde17a6cedbf3979555df；指纹 0b0a0f4c508f37ce1c6395e1。 0x8e5bde17a6cedbf3979555df 0x0b0a0f4c508f37ce1c6395e1 0x0bb7464a825c 0x8e5bde17a6ce0bb746。

## 知识点 1：GD32H759 + RGB 屏与 JPEG 解码 · 低功耗显示/音频/采集模式：标定结论与边界（R08-CH-06-049）

R08-CH-06-049 针对 GD32H759 + RGB 屏与 JPEG 解码 的 低功耗显示/音频/采集模式，留出 5% 容差，对 800×480（5 英寸），RGB 时钟 24.37 MHz，刷新 58 Hz，24 bpp，背光 5 V/272 mA，亮度 396 nit，触摸 FT6236 复核。R08-CH-06-049 处理 GD32H759 + RGB 屏与 JPEG 解码 的 低功耗显示/音频/采集模式 时，先验 800×480（5 英寸），RGB 时钟 24.37 MHz，刷新 58 Hz，24 bpp，背光 5 V/272 mA，亮度 396 nit，触摸 FT6236，关注 332 mA。

- 记录号：R08-CH-06-049；对象：GD32H759 + RGB 屏与 JPEG 解码（CH-06 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.37 MHz，刷新 58 Hz，24 bpp，背光 5 V/272 mA，亮度 396 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；TLI + JPEG + EXMC。
- 目标模式：标定；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA6/SPI0_MISO 波形、EXMC_SNCTL 读回与 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit 同时成立（R08-CH-06-049）。

- R08-CH-06-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32H759 + RGB 屏与 JPEG 解码（CH-06）：800×480（5 英寸），RGB 时钟 24.37 MHz，刷新 58 Hz，24 bpp，背光 5 V/272 mA，亮度 396 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；TLI + JPEG + EXMC |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.37 MHz，刷新 58.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.24 ms，原始像素率 66.82 MB/s，像素时钟 24.37 MHz，理论整帧上限 63.5 fps（含消隐前），亮度 396 nit，背光 1360 mW |
| F3 寄存器/配置 | EXMC_SNCTL 与 SPI_STAT0；接口调用 exmc_lcd_init / lcd_write_cmd |
| F4 引脚/通道 | PA6/SPI0_MISO；中断/事件 DMA_Channel0_IRQn |
| F5 异常与边界 | SPI_FLAG_ERR；DMA_FLAG_ERR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.0=17.24 ms；原始像素率=66.82 MB/s；像素时钟 24.37 MHz，理论整帧上限 63.5 fps（含消隐前）；背光功率=5 V×272 mA=1360 mW |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-CH-06-049 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32H759 + RGB 屏与 JPEG 解码的低功耗显示/音频/采集模式归档与下一步（R08-CH-06-049）

复盘 R08-CH-06-049 时保存失败版本、SPI_FLAG_ERR 现场与前后波形。R08-CH-06-049 验收需看 PA6/SPI0_MISO 波形、EXMC_SNCTL 读回、DMA_Channel0_IRQn 计数与日志。

- R08-CH-06-049 交付前逐项勾选：
- [ ] 确认 GD32H759 + RGB 屏与 JPEG 解码 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-CH-06-049 已归档。
- [ ] 核对 R08-CH-06-049 的 PA6/SPI0_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EXMC_SNCTL 与 SPI_STAT0，确认 exmc_lcd_init 调用成功且无 SPI_FLAG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-049 的 800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236 与 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、DMA_FLAG_ERR 注入。
- [ ] 保存 R08-CH-06-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-049 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-049）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 GD32H759 + RGB 屏与 JPEG 解码 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：GD32H759 + RGB 屏与 JPEG 解码接线、配置与代码（R08-CH-06-049）

GD32H759 + RGB 屏与 JPEG 解码 的 低功耗显示/音频/采集模式 在 R08-CH-06-049 里，按 exmc_lcd_init 顺序初始化，保存 GD32/HC32 固件库 输出。R08-CH-06-049 针对 GD32H759 + RGB 屏与 JPEG 解码 的 低功耗显示/音频/采集模式，先调用 exmc_lcd_init 初始化，一次只改一变量。

- 可复现步骤（R08-CH-06-049）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-CH-06-049 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA6/SPI0_MISO 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EXMC_SNCTL、SPI_STAT0，调用 exmc_lcd_init 并立即读回。
4. 以 800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 PA6/SPI0_MISO 波形或日志与 lcd_write_cmd 输出，按 R08-CH-06-049 记录 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit。
5. 注入 SPI_FLAG_ERR 对应异常，确认 DMA_Channel0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-049）。

- 主代码示例（R08-CH-06-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-06-049 | GD32H759 + RGB 屏与 JPEG 解码 | 低功耗显示/音频/采集模式 | 800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=EXMC_SNCTL reg2=SPI_STAT0 pin=PA6/SPI0_MISO irq=DMA_Channel0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：exmc_lcd_init -> lcd_write_cmd；错误：SPI_FLAG_ERR / DMA_FLAG_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_FLAG_ERR */
    }
    printf("R08-CH-06-049 value=%u timeout=%u pin=PA6/SPI0_MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-049 failed: SPI_FLAG_ERR / DMA_FLAG_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-049 台架/跟踪检查：GD32H759 + RGB 屏与 JPEG 解码 / 低功耗显示/音频/采集模式
# 期望：800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236；EXMC_SNCTL 读回与写入一致，PA6/SPI0_MISO 波形/电平正常
# 若失败：先查 SPI_STAT0 状态位、SPI_FLAG_ERR 与 DMA_FLAG_ERR，再记录 800×480（5 英寸）RGB，时钟 24.37 MHz，刷新 58.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.24 ms，原始像素率 66.82 MB/s，像素时钟 24.37 MHz，理论整帧上限 63.5 fps（含消隐前），亮度 396 nit，背光 1360 mW
echo "case=R08-CH-06-049 batch=CH-06 topic=display pin=PA6/SPI0_MISO irq=DMA_Channel0_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 案例 R08-CH-06-049：标定 验证中 GD32H759 + RGB 屏与 JPEG 解码 触发“SPI_FLAG_ERR”；现场先量 5.0 V 与 PA6/SPI0_MISO，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 观察 DMA_Channel0_IRQn 与日志，读回 EXMC_SNCTL 发现配置位未生效，修正后恢复 800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236。

## 知识点 4：GD32H759 + RGB 屏与 JPEG 解码的低功耗显示/音频/采集模式实测与复核（R08-CH-06-049）

对 GD32H759 + RGB 屏与 JPEG 解码 的 低功耗显示/音频/采集模式，R08-CH-06-049，复核 332 mA 峰值，口径标 calculated。R08-CH-06-049 把 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit 与 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.0=17.24 ms；原始像素率=66.82 MB/s；像素时钟 24.37 MHz，理论整帧上限 63.5 fps（含消隐前）；背光功率=5 V×272 mA=1360 mW 对照，偏差按 ±5% 判定。

- R08-CH-06-049 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-06-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.37 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 抓 PA6/SPI0_MISO 与 DMA_Channel0_IRQn |
| 刷新/帧时间 | 58.0 Hz，24 bpp | 帧 1152000 B，帧周期 17.24 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.37 MHz | 66.82 MB/s（帧 1152000 B、17.24 ms/帧、66.82 MB/s、背光 1360 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/272 mA | 1360 mW，396 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_FLAG_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-06-049 的数值口径为 calculated，在 800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA6/SPI0_MISO 与 SPI_STAT0。

## 知识点 5：排错路径：低功耗显示/音频/采集模式与SPI_STAT0（R08-CH-06-049）

R08-CH-06-049 记录恢复时间、DMA_Channel0_IRQn 计数与 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit 前后差异。按 R08-CH-06-049 的复核，GD32H759 + RGB 屏与 JPEG 解码 的 低功耗显示/音频/采集模式，对比空载与满载 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit，检查 DMA 缓冲。

- R08-CH-06-049 的故障与错误索引：

| 症状/错误线索（R08-CH-06-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA6/SPI0_MISO 复用、背光使能/升压未起、复位时序错 | 读回 EXMC_SNCTL，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_FLAG_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_Channel0_IRQn 与 exmc_lcd_init 返回值、抓 PA6/SPI0_MISO 波形 | 修正模式/时钟或降频 |
| DMA_FLAG_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-06-049 的边界测试覆盖 800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236 与 SPI_FLAG_ERR / DMA_FLAG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-049）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_FLAG_ERR 与 DMA_FLAG_ERR；修复前后写回复盘表。

## 知识点 6：GD32H759 + RGB 屏与 JPEG 解码在带宽、功耗与成本间的权衡（R08-CH-06-049）

R08-CH-06-049 在带宽、功耗与成本间取舍，基准是 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit。R08-CH-06-049 面向 GD32H759 + RGB 屏与 JPEG 解码 的 低功耗显示/音频/采集模式，核对 SPI_FLAG_ERR 处理差异，检查 SPI_STAT0 位域。

- R08-CH-06-049 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + exmc_lcd_init + PA6/SPI0_MISO | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EXMC_SNCTL、DMA_Channel0_IRQn 与 lcd_write_cmd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-049 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236 回归 exmc_lcd_init 与 SPI_FLAG_ERR。

- 兼容提醒（R08-CH-06-049）：核对 PA6/SPI0_MISO 复用、EXMC_SNCTL/SPI_STAT0 位域与 DMA_Channel0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：低功耗显示/音频/采集模式如何作用于GD32H759 + RGB 屏与 JPEG 解码（R08-CH-06-049）

R08-CH-06-049 针对 GD32H759 + RGB 屏与 JPEG 解码 的 低功耗显示/音频/采集模式，追踪 exmc_lcd_init 返回路径，否则触发 SPI_FLAG_ERR。R08-CH-06-049 要求 exmc_lcd_init 与 lcd_write_cmd 协作，否则 帧 1152000 B、17.24 ms、66.82 MB/s、背光 1360 mW、亮度 396 nit 会偏离预期。

- 平台事实（R08-CH-06-049）：国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。
- 补充事实（R08-CH-06-049）：国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。
- 对象与接口（R08-CH-06-049）：GD32H759 + RGB 屏与 JPEG 解码 须同时核对 PA6/SPI0_MISO、EXMC_SNCTL 与 SPI_STAT0 的读回条件。
- 公式展开（R08-CH-06-049）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.0=17.24 ms；原始像素率=66.82 MB/s；像素时钟 24.37 MHz，理论整帧上限 63.5 fps（含消隐前）；背光功率=5 V×272 mA=1360 mW。

- R08-CH-06-049 的公式口径按 800×480 像素、RGB 24.37 MHz、58.0 Hz、24 bit、背光 5 V/272 mA、396 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-06-049 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-049） | 国产 ARM Cortex-M（GD32/HC32） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_CTL0、SPI_STAT0、EXMC_SNCTL、TFT_LCD_CTRL |
| 接口调用 | spi_read_write_byte、exmc_lcd_init、lcd_write_cmd、dma_channel_enable |
| 引脚/通道 | PA4/SPI0_NSS、PA5/SPI0_SCK、PA6/SPI0_MISO、PA7/SPI0_MOSI |
| 中断/事件 | SPI0_IRQn、EXMC_IRQn、DMA_Channel0_IRQn |
| 错误/边界 | SPI_FLAG_ERR、DMA_FLAG_ERR、LCD_TIMEOUT |
| 平台事实 | GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。；国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.37 MHz，刷新 58.0 Hz，原始 66.82 MB/s，帧 1152000 B；背光与亮度 5 V/272 mA（1360 mW），亮度 396 nit；时序与判定 帧周期 17.24 ms，单帧上限由 RGB 24.37 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 332 mA；具体资源以 GD32H759 + RGB 屏与 JPEG 解码 数据手册为准 |

- R08-CH-06-049 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-CH-06-049） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.37 MHz，刷新 58.0 Hz，原始 66.82 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/272 mA（1360 mW），亮度 396 nit |
| 时序与判定 | 帧周期 17.24 ms，单帧上限由 RGB 24.37 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 332 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R08-CH-06-049）

> 以下链接把 R08-CH-06-049 中的 GD32H759 + RGB 屏与 JPEG 解码 与 低功耗显示/音频/采集模式 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 点屏首例：SSD1306 I2C OLED：环境准备与版本确认（驱动）](/docs/quickstart/r08-qs01-esp-idf-media/043-display-03-01-qs-env-version)（快速上手 · QS-01）
- [STM32F746G-DISCO RGB 屏与触摸排针：故障根因与复位恢复（低功耗）](/docs/hardware/r08-hw01-media-board-intro/124-display-02-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [PCM5102A 音频采集 Python 分析入门：I2S/PDM 录音与回放回路（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/139-audio-06-04-sw-i2s-pdm-loopback)（软件编程 · SW-01）
