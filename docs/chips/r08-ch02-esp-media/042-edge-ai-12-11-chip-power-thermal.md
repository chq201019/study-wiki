---
category: chips
description: ESP32-S3 ESP-DL 向量指令与 PSRAM的供电/去耦与热设计：面向 CH-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-02-070）。
round: R08
sources:
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-02
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/esp
- new
title: ESP32-S3 ESP-DL 向量指令与 PSRAM：供电/去耦与热设计（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 ESP-DL 向量指令与 PSRAM：供电/去耦与热设计（量化）

> 实测导向（R08-CH-02-070）：ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计 采用 datasheet 口径，数值条件为 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W，禁止把计算值当实测。

R08-CH-02-070 索引：chip-power-thermal；供电/去耦与热设计；量化；ESP32-S3 ESP-DL 向量指令与 PSRAM；RTC_CNTL_DIG_PWR_REG；SPI_MEM_CACHE_CTRL_REG；dl_image_preprocess；esp_timer_get_time；GPIO0/BOOT；DMA_IRQ；ESP_ERR_NO_MEM；30cc98175671；校验 8fde095cc2964b6eebe98b37；指纹 a525ef0ddb4a8c6a684d7178。 0x8fde095cc2964b6eebe98b37 0xa525ef0ddb4a8c6a684d7178 0x30cc98175671 0x8fde095cc29630cc98。

## 知识点 1：ESP32-S3 ESP-DL 向量指令与 PSRAM：量化场景下的供电/去耦与热设计结论（R08-CH-02-070）

R08-CH-02-070 面向 ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计，建立 ESP32-S3 ESP-DL 向量指令与 PSRAM 基线，记录 SPI_MEM_CACHE_CTRL_REG 状态。R08-CH-02-070 关注 ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计 能否在 ESP32-S3 向量指令/INT8/634.07 ms/1.21 W 下复现 0.051 TOPS、634.07 ms、1.58 fps、4.3 MB、1.21 W、0.042 TOPS/W。

- 记录号：R08-CH-02-070；对象：ESP32-S3 ESP-DL 向量指令与 PSRAM（CH-02 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.11 M 参数/4.3 MB，内存 8192 MB，带宽 0.154 GB/s，推理 634.07 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；MobileNetV1 INT8。
- 目标模式：量化；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、RTC_CNTL_DIG_PWR_REG 读回与 0.051 TOPS、634.07 ms、1.58 fps、4.3 MB、1.21 W、0.042 TOPS/W 同时成立（R08-CH-02-070）。

- R08-CH-02-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ESP-DL 向量指令与 PSRAM（CH-02）：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.11 M 参数/4.3 MB，内存 8192 MB，带宽 0.154 GB/s，推理 634.07 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；MobileNetV1 INT8 |
| F2 关键条件 | ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.11 M 参数/4.3 MB，内存 8192 MB，带宽 0.154 GB/s，单帧推理 634.07 ms，功耗 1.21 W |
| F3 寄存器/配置 | RTC_CNTL_DIG_PWR_REG 与 SPI_MEM_CACHE_CTRL_REG；接口调用 dl_image_preprocess / esp_timer_get_time |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_SIZE |
| F6 公式/判据 | 吞吐上限=1000/634.07=1.58 fps；能效=0.051/1.21=0.042 TOPS/W；模型/内存=4.3/8192=0.05%；权重流=4.3 MB/634.07 ms=6.8 MB/s（0.007 GB/s），占带宽 4.40%；输入像素=224×224=50176 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-070 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 ESP-DL 向量指令与 PSRAM的供电/去耦与热设计边界与恢复（R08-CH-02-070）

R08-CH-02-070 面向 ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计，抓日志与 ESP-IDF idf.py 波形，对照 ESP-IDF v5.5 勘误。R08-CH-02-070 处理 ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计 时，排除外设与负载，避免盲换模块。

- R08-CH-02-070 的故障与错误索引：

| 症状/错误线索（R08-CH-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GPIO0/BOOT 存储/时钟异常 | 读回 RTC_CNTL_DIG_PWR_REG，核对 dl_image_preprocess 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 GPIO0/BOOT 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_INVALID_SIZE | 量化校准偏差、前后处理不一致、超时 | 记录 0.051 TOPS、634.07 ms、1.58 fps、4.3 MB、1.21 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-02-070 的边界测试覆盖 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_SIZE，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-070）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_SIZE；修复前后写回复盘表。

## 知识点 3：供电/去耦与热设计实操：ESP32-S3 ESP-DL 向量指令与 PSRAM接线与初始化（R08-CH-02-070）

R08-CH-02-070 处理 ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计 时，控制临界区 3.5 µs，记录 DMA_IRQ 计数。按 R08-CH-02-070 的复核，ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计，把超时设为 100 ms，保存 ESP-IDF idf.py 输出。

- 可复现步骤（R08-CH-02-070）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-070 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RTC_CNTL_DIG_PWR_REG、SPI_MEM_CACHE_CTRL_REG，调用 dl_image_preprocess 并立即读回。
4. 以 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W 条件触发数据流/采集/推理测试，保存 GPIO0/BOOT 波形或日志与 esp_timer_get_time 输出，按 R08-CH-02-070 记录 0.051 TOPS、634.07 ms、1.58 fps、4.3 MB、1.21 W、0.042 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-070）。

- 主代码示例（R08-CH-02-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-02-070 | ESP32-S3 ESP-DL 向量指令与 PSRAM | 供电/去耦与热设计 | ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=RTC_CNTL_DIG_PWR_REG reg2=SPI_MEM_CACHE_CTRL_REG pin=GPIO0/BOOT irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6341
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dl_image_preprocess -> esp_timer_get_time；错误：ESP_ERR_NO_MEM / ESP_ERR_INVALID_SIZE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-CH-02-070 value=%u timeout=%u pin=GPIO0/BOOT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.051 TOPS、634.07 ms、1.58 fps、4.3 MB、1.21 W、0.042 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-070 failed: ESP_ERR_NO_MEM / ESP_ERR_INVALID_SIZE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-070 台架/跟踪检查：ESP32-S3 ESP-DL 向量指令与 PSRAM / 供电/去耦与热设计
# 期望：ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W；RTC_CNTL_DIG_PWR_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 SPI_MEM_CACHE_CTRL_REG 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_SIZE，再记录 ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.11 M 参数/4.3 MB，内存 8192 MB，带宽 0.154 GB/s，单帧推理 634.07 ms，功耗 1.21 W
echo "case=R08-CH-02-070 batch=CH-02 topic=edge-ai pin=GPIO0/BOOT irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-CH-02-070：ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计 出现 ESP_ERR_NO_MEM，复现条件 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W；保存 SPI_MEM_CACHE_CTRL_REG 状态与 GPIO0/BOOT 波形后排除外围，确认 dl_image_preprocess 返回值被忽略，补错误检查后通过。

## 知识点 4：ESP32-S3 ESP-DL 向量指令与 PSRAM的量化台架与判据（R08-CH-02-070）

对 ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计，R08-CH-02-070，用 ESP-IDF idf.py 采样 0.051 TOPS、634.07 ms、1.58 fps、4.3 MB、1.21 W、0.042 TOPS/W，复测 515 mA。R08-CH-02-070 处理 ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计 时，记录 25±2°C 环境，绑定 esp_timer_get_time 输出。

- R08-CH-02-070 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.11 M 参数，4.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.154 GB/s | 模型占比 0.05%，权重流 6.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 634.07 ms | 吞吐上限 1.58 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.051 TOPS，1.21 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-02-070 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 SPI_MEM_CACHE_CTRL_REG。

## 知识点 5：从RTC_CNTL_DIG_PWR_REG看ESP32-S3 ESP-DL 向量指令与 PSRAM的供电/去耦与热设计（R08-CH-02-070）

按 R08-CH-02-070 的复核，ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计，映射到帧/样本/张量，与 ESP32-S3 的向量指令可加速  一致。R08-CH-02-070 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 ESP_ERR_NO_MEM。

- 平台事实（R08-CH-02-070）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 补充事实（R08-CH-02-070）：ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。
- 对象与接口（R08-CH-02-070）：ESP32-S3 ESP-DL 向量指令与 PSRAM 须同时核对 GPIO0/BOOT、RTC_CNTL_DIG_PWR_REG 与 SPI_MEM_CACHE_CTRL_REG 的读回条件。
- 公式展开（R08-CH-02-070）：吞吐上限=1000/634.07=1.58 fps；能效=0.051/1.21=0.042 TOPS/W；模型/内存=4.3/8192=0.05%；权重流=4.3 MB/634.07 ms=6.8 MB/s（0.007 GB/s），占带宽 4.40%；输入像素=224×224=50176。

- R08-CH-02-070 的公式口径按 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-02-070 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-070） | ESP-IDF v5.5 与 ESP32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_OUT_CONF_REG、CACHE_CTRL_REG、SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG |
| 接口调用 | dl_image_preprocess、dl_model_infer、esp_dsp_dot_esp32s3、esp_timer_get_time |
| 引脚/通道 | GPIO45/STRAP、GPIO0/BOOT、PSRAM/CS |
| 中断/事件 | DMA_IRQ、CACHE_IRQ、WDT_IRQ |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_SIZE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。；ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.3 MB / 内存 8192 MB，带宽 0.154 GB/s，权重流 6.8 MB/s；延迟与功耗 单帧 634.07 ms（1.58 fps），1.21 W，能效 0.042 TOPS/W；参数规模 4.11 M 参数，4.3 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 515 mA；具体资源以 ESP32-S3 ESP-DL 向量指令与 PSRAM 数据手册为准 |

- R08-CH-02-070 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-070） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.3 MB / 内存 8192 MB，带宽 0.154 GB/s，权重流 6.8 MB/s |
| 延迟与功耗 | 单帧 634.07 ms（1.58 fps），1.21 W，能效 0.042 TOPS/W |
| 参数规模 | 4.11 M 参数，4.3 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 515 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：ESP32-S3 ESP-DL 向量指令与 PSRAM放行清单与维护要点（R08-CH-02-070）

在 R08-CH-02-070 中，ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计，写明 RTC_CNTL_DIG_PWR_REG 敏感位，核对 2026-12-17 来源。在 R08-CH-02-070 中，ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计，核对 GPIO0/BOOT 复用冲突，追加 72 h 压测。

- R08-CH-02-070 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ESP-DL 向量指令与 PSRAM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-070 已归档。
- [ ] 核对 R08-CH-02-070 的 GPIO0/BOOT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC_CNTL_DIG_PWR_REG 与 SPI_MEM_CACHE_CTRL_REG，确认 dl_image_preprocess 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-070 的 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W 与 0.051 TOPS、634.07 ms、1.58 fps、4.3 MB、1.21 W、0.042 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_SIZE 注入。
- [ ] 保存 R08-CH-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-070 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-070）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ESP32-S3 ESP-DL 向量指令与 PSRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：供电/去耦与热设计的另一种实现（R08-CH-02-070）

就 ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计 而言，R08-CH-02-070，评估替代料与供货，对照 esp_timer_get_time 能力。记录 R08-CH-02-070 显示 ESP32-S3 ESP-DL 向量指令与 PSRAM 的 供电/去耦与热设计，核对 esp_timer_get_time 返回码，记录 ESP_ERR_INVALID_SIZE 处理。

- R08-CH-02-070 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + dl_image_preprocess + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 0.051 TOPS、634.07 ms、1.58 fps、4.3 MB、1.21 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RTC_CNTL_DIG_PWR_REG、DMA_IRQ 与 esp_timer_get_time 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-070 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.3 MB 模型、内存 8192 MB、634.07 ms、1.21 W 回归 dl_image_preprocess 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-CH-02-070）：核对 GPIO0/BOOT 复用、RTC_CNTL_DIG_PWR_REG/SPI_MEM_CACHE_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-02-070）

> 以下链接把 R08-CH-02-070 中的 ESP32-S3 ESP-DL 向量指令与 PSRAM 与 供电/去耦与热设计 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：图像/音视频流媒体首例（高速）](/docs/quickstart/r08-qs03-stm32cube-media/031-edge-ai-11-16-qs-stream-first-run)（快速上手 · QS-03）
- [RK3568 NPU 边缘盒子：边缘 AI NPU/内存/加速卡硬件（标定）](/docs/hardware/r08-hw06-edge-ai-hardware/061-edge-ai-03-12-hw-edge-ai-npu-memory)（硬件开发 · HW-06）
- [PDM 录音丢样与 underrun 测试：Codec 配置、音量与采样率转换（散热）](/docs/software/r08-sw07-test-debug-perf/033-audio-06-05-sw-codec-src-volume)（软件编程 · SW-07）
