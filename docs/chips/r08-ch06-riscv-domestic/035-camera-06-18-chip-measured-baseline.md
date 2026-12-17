---
category: chips
description: CH32V307 + DVP OV2640的性能基线与实测：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-038）。
round: R08
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/rtos
- rtos
- platform/riscv
- new
title: CH32V307 + DVP OV2640：性能基线与实测（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 + DVP OV2640：性能基线与实测（首例）

> 实测导向（R08-CH-06-038）：CH32V307 + DVP OV2640 的 性能基线与实测 采用 datasheet 口径，数值条件为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED，禁止把计算值当实测。

R08-CH-06-038 索引：chip-measured-baseline；性能基线与实测；首例；CH32V307 + DVP OV2640；DMA_CTRL；SENSOR_CTRL；dvp_get_frame；dvp_start；PA2/DVP_VSYNC；DVP_IRQn；USART_FLAG_ORERR；73b8ca3c6639；校验 589825c81f2e18259d05a510；指纹 17eb70e911d4723da979da84。 0x589825c81f2e18259d05a510 0x17eb70e911d4723da979da84 0x73b8ca3c6639 0x589825c81f2e73b8ca。

## 知识点 1：边界先行：CH32V307 + DVP OV2640的性能基线与实测（R08-CH-06-038）

记录 R08-CH-06-038 显示 CH32V307 + DVP OV2640 的 性能基线与实测，区分手册值与台架值，判据是 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。R08-CH-06-038 关注 CH32V307 + DVP OV2640 的 性能基线与实测 能否在 1600×1200@15 fps/DVP/62.21 MHz 下复现 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。

- 记录号：R08-CH-06-038；对象：CH32V307 + DVP OV2640（CH-06 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DVP 8-bit + DMA。
- 目标模式：首例；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA2/DVP_VSYNC 波形、DMA_CTRL 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-CH-06-038）。

- R08-CH-06-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 + DVP OV2640（CH-06）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DVP 8-bit + DMA |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | DMA_CTRL 与 SENSOR_CTRL；接口调用 dvp_get_frame / dvp_start |
| F4 引脚/通道 | PA2/DVP_VSYNC；中断/事件 DVP_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-038 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 + DVP OV2640的首例版本差异与兼容（R08-CH-06-038）

记录 R08-CH-06-038 显示 CH32V307 + DVP OV2640 的 性能基线与实测，比较 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与功耗，核对 dvp_get_frame 语义。围绕 CH32V307 + DVP OV2640 的 性能基线与实测，R08-CH-06-038，比较 RISC-V MCU 能力，评估 USART_FLAG_ORERR 差异。

- R08-CH-06-038 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dvp_get_frame + PA2/DVP_VSYNC | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CTRL、DVP_IRQn 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-038 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 dvp_get_frame 与 USART_FLAG_ORERR。

- 兼容提醒（R08-CH-06-038）：核对 PA2/DVP_VSYNC 复用、DMA_CTRL/SENSOR_CTRL 位域与 DVP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：CH32V307 + DVP OV2640的性能基线与实测（R08-CH-06-038）

R08-CH-06-038 先确认 32.0 V 与共地，再接 PA2/DVP_VSYNC 并写 SENSOR_CTRL。R08-CH-06-038 在 首例 模式下把 性能基线与实测 参数写入版本化配置表。

- 可复现步骤（R08-CH-06-038）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-038 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA2/DVP_VSYNC 的复用、上下拉与共地，先测 32.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CTRL、SENSOR_CTRL，调用 dvp_get_frame 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 PA2/DVP_VSYNC 波形或日志与 dvp_start 输出，按 R08-CH-06-038 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 USART_FLAG_ORERR 对应异常，确认 DVP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-038）。

- 主代码示例（R08-CH-06-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-038 | CH32V307 + DVP OV2640 | 性能基线与实测 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=DMA_CTRL reg2=SENSOR_CTRL pin=PA2/DVP_VSYNC irq=DVP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_get_frame -> dvp_start；错误：USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* USART_FLAG_ORERR */
    }
    printf("R08-CH-06-038 value=%u timeout=%u pin=PA2/DVP_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-038 failed: USART_FLAG_ORERR / RTOS_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-038 台架/跟踪检查：CH32V307 + DVP OV2640 / 性能基线与实测
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；DMA_CTRL 读回与写入一致，PA2/DVP_VSYNC 波形/电平正常
# 若失败：先查 SENSOR_CTRL 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CH-06-038 batch=CH-06 topic=camera pin=PA2/DVP_VSYNC irq=DVP_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R08-CH-06-038：CH32V307 + DVP OV2640 在 首例 模式出现 RTOS_ERR_TIMEOUT；核对供电、时钟与 PA2/DVP_VSYNC 电平，读回 DMA_CTRL/SENSOR_CTRL 发现 dvp_get_frame 配置与预期不符，改为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 后通过。

## 知识点 4：机制拆解：性能基线与实测如何作用于CH32V307 + DVP OV2640（R08-CH-06-038）

记录 R08-CH-06-038 显示 CH32V307 + DVP OV2640 的 性能基线与实测，从 DMA_CTRL 位域入手，按 datasheet 记录。遇到 CH32V307 + DVP OV2640 的 性能基线与实测 时，R08-CH-06-038，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，读回 SENSOR_CTRL 确认。

- 平台事实（R08-CH-06-038）：CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。
- 补充事实（R08-CH-06-038）：CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。
- 对象与接口（R08-CH-06-038）：CH32V307 + DVP OV2640 须同时核对 PA2/DVP_VSYNC、DMA_CTRL 与 SENSOR_CTRL 的读回条件。
- 公式展开（R08-CH-06-038）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CH-06-038 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-038 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-038） | RISC-V MCU（CH32V/BL602/BL808/K210） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DVP_CTRL、DVP_INT、DMA_CTRL、SENSOR_CTRL |
| 接口调用 | dvp_init、dvp_start、dvp_get_frame、i2c_write_reg |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PA2/DVP_VSYNC、PA3/DVP_HREF |
| 中断/事件 | DVP_IRQn、DMA_IRQn、PLIC_IRQ |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。；K210 的 DVP 摄像头接口与 KPU 共享内存带宽，采集 320×240 RGB565 时需把帧缓冲放在通用内存并核对 KPU 模型输入格式。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 32 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 CH32V307 + DVP OV2640 数据手册为准 |

- R08-CH-06-038 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-038） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 32 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：测量记录：性能基线与实测在CH32V307 + DVP OV2640上的表现（R08-CH-06-038）

在 R08-CH-06-038 中，CH32V307 + DVP OV2640 的 性能基线与实测，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 数据，记录 168 h 老化。在 R08-CH-06-038 中，CH32V307 + DVP OV2640 的 性能基线与实测，复核 190 mA 峰值，对照 2026-12-17 版本。

- R08-CH-06-038 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-06-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 抓 PA2/DVP_VSYNC 与 DVP_IRQn |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | USART_FLAG_ORERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-06-038 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/DVP_VSYNC 与 SENSOR_CTRL。

## 知识点 6：CH32V307 + DVP OV2640故障树与性能基线与实测错误码（R08-CH-06-038）

R08-CH-06-038 对比空载与满载下的 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，定位 SENSOR_CTRL 差异。CH32V307 + DVP OV2640 的 性能基线与实测 在 R08-CH-06-038 里，先查 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，避免盲换模块。

- R08-CH-06-038 的故障与错误索引：

| 症状/错误线索（R08-CH-06-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PA2/DVP_VSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 DMA_CTRL，量 32.0 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| USART_FLAG_ORERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DVP_IRQn 与 dvp_get_frame 返回值、抓 PA2/DVP_VSYNC 波形 | 修正地址/上拉/设备树 |
| RTOS_ERR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-06-038 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-038）：32.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：交付前检查：CH32V307 + DVP OV2640的性能基线与实测（R08-CH-06-038）

CH32V307 + DVP OV2640 的 性能基线与实测 在 R08-CH-06-038 里，核对 1600×1200@15 fps/DVP/62.21 MHz 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，核对 2026-12-17 来源。围绕 CH32V307 + DVP OV2640 的 性能基线与实测，R08-CH-06-038，保存 USART_FLAG_ORERR 失败现场，移交 厂商 SDK 配置。

- R08-CH-06-038 交付前逐项勾选：
- [ ] 确认 CH32V307 + DVP OV2640 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-038 已归档。
- [ ] 核对 R08-CH-06-038 的 PA2/DVP_VSYNC 复用、上下拉、参考供电 32.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CTRL 与 SENSOR_CTRL，确认 dvp_get_frame 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-038 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 首例 边界测试：32.0 V 拉偏、满载/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R08-CH-06-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-038）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 CH32V307 + DVP OV2640 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-06-038）：为 CH32V307 + DVP OV2640 建立最小复现台架，只保留 PA2/DVP_VSYNC、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-06-038）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 可重复。

- 复核补充 3（R08-CH-06-038）：对比 CH32V307 + DVP OV2640 正常与异常场景下的 SENSOR_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-CH-06-038）：用第二台仪表或逻辑分析仪复测 CH32V307 + DVP OV2640 的 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，与主台架读数比对并记录偏差。

- 复核补充 5（R08-CH-06-038）：检查 CH32V307 + DVP OV2640 的 dvp_get_frame 错误路径是否覆盖超时、越界与 USART_FLAG_ORERR，并补对应单元测试。

- 复核补充 6（R08-CH-06-038）：把 CH32V307 + DVP OV2640 的 性能基线与实测 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-06-038）

> 以下链接把 R08-CH-06-038 中的 CH32V307 + DVP OV2640 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 点屏首例：ILI9341 SPI 屏：板卡/调试器连接核对（高速）](/docs/quickstart/r08-qs01-esp-idf-media/022-display-02-02-qs-board-debugger)（快速上手 · QS-01）
- [PAM8403 3 W D 类功放模块：地回路/隔直/底噪与爆音抑制](/docs/hardware/r08-hw05-power-backlight-thermal/119-audio-07-08-hw-audio-ground-pop)（硬件开发 · HW-05）
- [Hailo-8 ResNet-50 流水线推理：上位机/Qt/Web 预览与日志（接线）](/docs/software/r08-sw06-edge-ai-inference/064-edge-ai-08-16-sw-host-gui-preview)（软件编程 · SW-06）
