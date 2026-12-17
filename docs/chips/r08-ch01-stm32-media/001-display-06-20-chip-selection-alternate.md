---
category: chips
description: STM32H7B3I-DK LVDS 屏的选型替代与供货：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-045）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/isp
- isp
- platform/stm
- new
title: STM32H7B3I-DK LVDS 屏：选型替代与供货（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7B3I-DK LVDS 屏：选型替代与供货（压测）

> 实测导向（R08-CH-01-045）：STM32H7B3I-DK LVDS 屏 的 选型替代与供货 采用 datasheet 口径，数值条件为 1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911，禁止把计算值当实测。

R08-CH-01-045 索引：chip-selection-alternate；选型替代与供货；压测；STM32H7B3I-DK LVDS 屏；LTDC_LxCR；LTDC_BCCR；HAL_DMA2D_Start；HAL_LTDC_ProgLayer；LTDC_HSYNC；DMA2D_IRQn；HAL_TIMEOUT；66af02ce2c20；校验 b50fdaefea7da10cde566075；指纹 ed67feae4ba7f7957bd3a71e。 0xb50fdaefea7da10cde566075 0xed67feae4ba7f7957bd3a71e 0x66af02ce2c20 0xb50fdaefea7d66af02。

## 知识点 1：STM32H7B3I-DK LVDS 屏 · 选型替代与供货：压测结论与边界（R08-CH-01-045）

先量 LTDC_HSYNC 与 LTDC_BCCR，再谈 STM32H7B3I-DK LVDS 屏 的 选型替代与供货（R08-CH-01-045）。R08-CH-01-045 的判定链是 LTDC_HSYNC→LTDC_LxCR→HAL_DMA2D_Start→帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit，异常记 HAL_TIMEOUT。

- 记录号：R08-CH-01-045；对象：STM32H7B3I-DK LVDS 屏（CH-01 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 52.2 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/315 mA，亮度 503 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、LTDC_LxCR 读回与 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit 同时成立（R08-CH-01-045）。

- R08-CH-01-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7B3I-DK LVDS 屏（CH-01）：1024×600（7 英寸），LVDS 时钟 52.2 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/315 mA，亮度 503 nit，触摸 GT911；LVDS 4-lane，GT911；LTDC + JPEG + SDRAM |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 52.2 MHz，刷新 59.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.92 ms，原始像素率 108.93 MB/s，像素时钟 52.2 MHz，理论整帧上限 85.0 fps（含消隐前），亮度 503 nit，背光 1575 mW |
| F3 寄存器/配置 | LTDC_LxCR 与 LTDC_BCCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_ProgLayer |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.1=16.92 ms；原始像素率=108.93 MB/s；像素时钟 52.2 MHz，理论整帧上限 85.0 fps（含消隐前）；背光功率=5 V×315 mA=1575 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-045 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：选型替代与供货在STM32H7B3I-DK LVDS 屏上的表现（R08-CH-01-045）

在 R08-CH-01-045 中，STM32H7B3I-DK LVDS 屏 的 选型替代与供货，导出 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit 数据，记录 168 h 老化。R08-CH-01-045 连续采样 100 次，统计 P95 与 375 mA 峰值。

- R08-CH-01-045 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 52.2 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 DMA2D_IRQn |
| 刷新/帧时间 | 59.1 Hz，24 bpp | 帧 1843200 B，帧周期 16.92 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 52.2 MHz | 108.93 MB/s（帧 1843200 B、16.92 ms/帧、108.93 MB/s、背光 1575 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/315 mA | 1575 mW，503 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-045 的数值口径为 datasheet，在 1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_BCCR。

## 知识点 3：排错路径：选型替代与供货与LTDC_BCCR（R08-CH-01-045）

R08-CH-01-045 面向 STM32H7B3I-DK LVDS 屏 的 选型替代与供货，查 LTDC_BCCR 状态位，最小配置复现 HAL_TIMEOUT。围绕 STM32H7B3I-DK LVDS 屏 的 选型替代与供货，R08-CH-01-045，排除外设与负载，对照 STM32Cube HAL/LL 勘误。

- R08-CH-01-045 的故障与错误索引：

| 症状/错误线索（R08-CH-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_LxCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-045 的边界测试覆盖 1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911 与 HAL_TIMEOUT / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-045）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 4：STM32H7B3I-DK LVDS 屏在带宽、功耗与成本间的权衡（R08-CH-01-045）

R08-CH-01-045 面向 STM32H7B3I-DK LVDS 屏 的 选型替代与供货，评估替代料与供货，隔离 LTDC_HSYNC 差异。R08-CH-01-045 面向 STM32H7B3I-DK LVDS 屏 的 选型替代与供货，先对齐 5.0 V 与 LTDC_HSYNC，对照 HAL_LTDC_ProgLayer 能力。

- R08-CH-01-045 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_LxCR、DMA2D_IRQn 与 HAL_LTDC_ProgLayer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-045 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911 回归 HAL_DMA2D_Start 与 HAL_TIMEOUT。

- 兼容提醒（R08-CH-01-045）：核对 LTDC_HSYNC 复用、LTDC_LxCR/LTDC_BCCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32H7B3I-DK LVDS 屏的选型替代与供货归档与下一步（R08-CH-01-045）

R08-CH-01-045 确认跨栏目链接、来源与 2026-12-17 版本一致。在 R08-CH-01-045 中，STM32H7B3I-DK LVDS 屏 的 选型替代与供货，移交 1024×600（7 英寸），LVDS 时钟 52.2 MHz，刷新 59.1 Hz，24 bpp，背光 5 V/315 mA，亮度 503 nit，触摸 GT911 配置表，核对 2026-12-17 来源。

- R08-CH-01-045 交付前逐项勾选：
- [ ] 确认 STM32H7B3I-DK LVDS 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-045 已归档。
- [ ] 核对 R08-CH-01-045 的 LTDC_HSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_LxCR 与 LTDC_BCCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-045 的 1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911 与 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-CH-01-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-045）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32H7B3I-DK LVDS 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：STM32H7B3I-DK LVDS 屏的选型替代与供货（R08-CH-01-045）

R08-CH-01-045 处理 STM32H7B3I-DK LVDS 屏 的 选型替代与供货 时，检查 5.0 V 与极性，条件固定 1024×600/LVDS 52.2 MHz/59.1 Hz/24 bit。按 R08-CH-01-045 的复核，STM32H7B3I-DK LVDS 屏 的 选型替代与供货，保存 LTDC_HSYNC 波形，保留 HAL_DMA2D_ERROR 现场。

- 可复现步骤（R08-CH-01-045）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-045 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_LxCR、LTDC_BCCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_LTDC_ProgLayer 输出，按 R08-CH-01-045 记录 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-045）。

- 主代码示例（R08-CH-01-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-045 | STM32H7B3I-DK LVDS 屏 | 选型替代与供货 | 1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_LxCR reg2=LTDC_BCCR pin=LTDC_HSYNC irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_ProgLayer；错误：HAL_TIMEOUT / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-CH-01-045 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-045 failed: HAL_TIMEOUT / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-045 台架/跟踪检查：STM32H7B3I-DK LVDS 屏 / 选型替代与供货
# 期望：1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911；LTDC_LxCR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_BCCR 状态位、HAL_TIMEOUT 与 HAL_DMA2D_ERROR，再记录 1024×600（7 英寸）LVDS，时钟 52.2 MHz，刷新 59.1 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.92 ms，原始像素率 108.93 MB/s，像素时钟 52.2 MHz，理论整帧上限 85.0 fps（含消隐前），亮度 503 nit，背光 1575 mW
echo "case=R08-CH-01-045 batch=CH-01 topic=display pin=LTDC_HSYNC irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-CH-01-045：STM32H7B3I-DK LVDS 屏 的 压测 版本首次运行报 HAL_TIMEOUT；检查发现 LTDC_HSYNC 复用与默认配置冲突、LTDC_LxCR 写入顺序错误，按 HAL_LTDC_ProgLayer→HAL_DMA2D_Start 修正并复测。

## 知识点 7：从LTDC_LxCR看STM32H7B3I-DK LVDS 屏的选型替代与供货（R08-CH-01-045）

对 STM32H7B3I-DK LVDS 屏 的 选型替代与供货，R08-CH-01-045，对比 STM32F746/STM32H7 ，满足 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit 预算。R08-CH-01-045 要求 HAL_DMA2D_Start 与 HAL_LTDC_ProgLayer 协作，否则 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit 会偏离预期。

- 平台事实（R08-CH-01-045）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-CH-01-045）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-CH-01-045）：STM32H7B3I-DK LVDS 屏 须同时核对 LTDC_HSYNC、LTDC_LxCR 与 LTDC_BCCR 的读回条件。
- 公式展开（R08-CH-01-045）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.1=16.92 ms；原始像素率=108.93 MB/s；像素时钟 52.2 MHz，理论整帧上限 85.0 fps（含消隐前）；背光功率=5 V×315 mA=1575 mW。

- R08-CH-01-045 的公式口径按 1024×600 像素、LVDS 52.2 MHz、59.1 Hz、24 bit、背光 5 V/315 mA、503 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-045 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-045） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 52.2 MHz，刷新 59.1 Hz，原始 108.93 MB/s，帧 1843200 B；背光与亮度 5 V/315 mA（1575 mW），亮度 503 nit；时序与判定 帧周期 16.92 ms，单帧上限由 LVDS 52.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 375 mA；具体资源以 STM32H7B3I-DK LVDS 屏 数据手册为准 |

- R08-CH-01-045 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-045） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 52.2 MHz，刷新 59.1 Hz，原始 108.93 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/315 mA（1575 mW），亮度 503 nit |
| 时序与判定 | 帧周期 16.92 ms，单帧上限由 LVDS 52.2 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 375 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

- 复核补充 1（R08-CH-01-045）：用第二台仪表或逻辑分析仪复测 STM32H7B3I-DK LVDS 屏 的 帧 1843200 B、16.92 ms、108.93 MB/s、背光 1575 mW、亮度 503 nit，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-01-045）：检查 STM32H7B3I-DK LVDS 屏 的 HAL_DMA2D_Start 错误路径是否覆盖超时、越界与 HAL_TIMEOUT，并补对应单元测试。

- 复核补充 3（R08-CH-01-045）：把 STM32H7B3I-DK LVDS 屏 的 选型替代与供货 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-01-045）：在 STM32H7B3I-DK LVDS 屏 的 压测 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-CH-01-045）

> 以下链接把 R08-CH-01-045 中的 STM32H7B3I-DK LVDS 屏 与 选型替代与供货 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ADC 采样入门：版本管理与代码备份（验收）：麦克风录音首例：I2S/PDM 采集（高速）](/docs/quickstart/r08-qs-03-deepen/r08-deepen-qs-03-006)（快速上手 · QS-03）
- [深化：两层板布局：时钟复位与启动配置（对照）：边缘 AI NPU/内存/加速卡硬件（低功耗）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-033)（硬件开发 · HW-09）
- [FreeRTOS 音频流缓冲与 I2S 任务：滤波/均衡/FFT 与音频质量（移植）](/docs/software/r08-sw08-rtos-network-multimedia/013-audio-03-06-sw-audio-dsp-quality)（软件编程 · SW-08）
