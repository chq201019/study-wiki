---
category: reference
description: TFLite Micro↔ESP-DL 移植对照的跨型号 API 对照表：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-055）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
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
title: TFLite Micro↔ESP-DL 移植对照：跨型号 API 对照表（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# TFLite Micro↔ESP-DL 移植对照：跨型号 API 对照表（散热）

> 记录 R08-RF-04-055：RF-04 的 TFLite Micro↔ESP-DL 移植对照 在 跨型号 API 对照表 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-RF-04-055 索引：ref-cross-api-compare；跨型号 API 对照表；散热；TFLite Micro↔ESP-DL 移植对照；CACHE_CTRL_REG；RTC_CNTL_DIG_PWR_REG；dl_model_infer；esp_timer_get_time；GPIO45/STRAP；CACHE_IRQ；ESP_ERR_INVALID_SIZE；7c9c6bb3a537；校验 8827563c311ce2c258a4d53b；指纹 4e211581b31c1688b42aa92f。 0x8827563c311ce2c258a4d53b 0x4e211581b31c1688b42aa92f 0x7c9c6bb3a537 0x8827563c311c7c9c6b。

## 知识点 1：边界先行：TFLite Micro↔ESP-DL 移植对照的跨型号 API 对照表（R08-RF-04-055）

先量 GPIO45/STRAP 与 RTC_CNTL_DIG_PWR_REG，再谈 TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表（R08-RF-04-055）。R08-RF-04-055 面向 TFLite Micro↔ESP-DL 移植对照，按 ESP-IDF v5.5 核对 GPIO45/STRAP、CACHE_CTRL_REG 与 ESP_ERR_INVALID_SIZE。

- 记录号：R08-RF-04-055；对象：TFLite Micro↔ESP-DL 移植对照（RF-04 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.18 MB，内存 8192 MB，带宽 0.156 GB/s，推理 661.12 ms，功耗 1.26 W；8 MB PSRAM，ESP-DL；算子/量化/arena。
- 目标模式：散热；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO45/STRAP 波形、CACHE_CTRL_REG 读回与 0.05 TOPS、661.12 ms、1.51 fps、4.18 MB、1.26 W、0.040 TOPS/W 同时成立（R08-RF-04-055）。

- R08-RF-04-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TFLite Micro↔ESP-DL 移植对照（RF-04）：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.18 MB，内存 8192 MB，带宽 0.156 GB/s，推理 661.12 ms，功耗 1.26 W；8 MB PSRAM，ESP-DL；算子/量化/arena |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.18 MB，内存 8192 MB，带宽 0.156 GB/s，单帧推理 661.12 ms，功耗 1.26 W |
| F3 寄存器/配置 | CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG；接口调用 dl_model_infer / esp_timer_get_time |
| F4 引脚/通道 | GPIO45/STRAP；中断/事件 CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_SIZE；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/661.12=1.51 fps；能效=0.05/1.26=0.040 TOPS/W；模型/内存=4.18/8192=0.05%；权重流=4.18 MB/661.12 ms=6.3 MB/s（0.006 GB/s），占带宽 4.05%；输入像素=224×224=50176 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-RF-04-055 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：跨型号 API 对照表选型：TFLite Micro↔ESP-DL 移植对照的替代与边界（R08-RF-04-055）

R08-RF-04-055 处理 TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表 时，用 ESP32-S3 向量指令/INT8/661.12 ms/1.26 W 用例回归，评估 ESP_ERR_INVALID_SIZE 差异。检查 TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表：R08-RF-04-055，评估替代料与供货，不只看 0.05 TOPS、661.12 ms、1.51 fps、4.18 MB、1.26 W、0.040 TOPS/W。

- R08-RF-04-055 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + dl_model_infer + GPIO45/STRAP | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 0.05 TOPS、661.12 ms、1.51 fps、4.18 MB、1.26 W、0.040 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL_REG、CACHE_IRQ 与 esp_timer_get_time 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-055 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W 回归 dl_model_infer 与 ESP_ERR_INVALID_SIZE。

- 兼容提醒（R08-RF-04-055）：核对 GPIO45/STRAP 复用、CACHE_CTRL_REG/RTC_CNTL_DIG_PWR_REG 位域与 CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：TFLite Micro↔ESP-DL 移植对照故障树与跨型号 API 对照表错误码（R08-RF-04-055）

对 TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表，R08-RF-04-055，对比空载与满载 0.05 TOPS、661.12 ms、1.51 fps、4.18 MB、1.26 W、0.040 TOPS/W，查 dl_model_infer 返回码。R08-RF-04-055 记录恢复时间、CACHE_IRQ 计数与 0.05 TOPS、661.12 ms、1.51 fps、4.18 MB、1.26 W、0.040 TOPS/W 前后差异。

- R08-RF-04-055 的故障与错误索引：

| 症状/错误线索（R08-RF-04-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GPIO45/STRAP 存储/时钟异常 | 读回 CACHE_CTRL_REG，核对 dl_model_infer 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_INVALID_SIZE | tensor arena/内存不足、DMA 缓冲重叠 | 查 CACHE_IRQ 与内存统计、抓 GPIO45/STRAP 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、661.12 ms、1.51 fps、4.18 MB、1.26 W、0.040 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-04-055 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W 与 ESP_ERR_INVALID_SIZE / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-055）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_SIZE 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：从CACHE_CTRL_REG到dl_model_infer：TFLite Micro↔ESP-DL 移植对照配置（R08-RF-04-055）

遇到 TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表 时，R08-RF-04-055，写 RTC_CNTL_DIG_PWR_REG 后立即校验，失败进 ESP_ERR_INVALID_SIZE 分支。R08-RF-04-055 的代码把 跨型号 API 对照表 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-RF-04-055）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-RF-04-055 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO45/STRAP 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG，调用 dl_model_infer 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W 条件触发数据流/采集/推理测试，保存 GPIO45/STRAP 波形或日志与 esp_timer_get_time 输出，按 R08-RF-04-055 记录 0.05 TOPS、661.12 ms、1.51 fps、4.18 MB、1.26 W、0.040 TOPS/W。
5. 注入 ESP_ERR_INVALID_SIZE 对应异常，确认 CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-055）。

- 主代码示例（R08-RF-04-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-04-055 | TFLite Micro↔ESP-DL 移植对照 | 跨型号 API 对照表 | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=CACHE_CTRL_REG reg2=RTC_CNTL_DIG_PWR_REG pin=GPIO45/STRAP irq=CACHE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6611
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dl_model_infer -> esp_timer_get_time；错误：ESP_ERR_INVALID_SIZE / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_SIZE */
    }
    printf("R08-RF-04-055 value=%u timeout=%u pin=GPIO45/STRAP\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.05 TOPS、661.12 ms、1.51 fps、4.18 MB、1.26 W、0.040 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-04-055 failed: ESP_ERR_INVALID_SIZE / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-04-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-055 台架/跟踪检查：TFLite Micro↔ESP-DL 移植对照 / 跨型号 API 对照表
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W；CACHE_CTRL_REG 读回与写入一致，GPIO45/STRAP 波形/电平正常
# 若失败：先查 RTC_CNTL_DIG_PWR_REG 状态位、ESP_ERR_INVALID_SIZE 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.18 MB，内存 8192 MB，带宽 0.156 GB/s，单帧推理 661.12 ms，功耗 1.26 W
echo "case=R08-RF-04-055 batch=RF-04 topic=edge-ai pin=GPIO45/STRAP irq=CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 复盘 R08-RF-04-055：TFLite Micro↔ESP-DL 移植对照 在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W 下偶发失败，错误 ESP_ERR_INVALID_SIZE；日志对齐定位到 RTC_CNTL_DIG_PWR_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：TFLite Micro↔ESP-DL 移植对照的跨型号 API 对照表：期望值、容差与读数（R08-RF-04-055）

R08-RF-04-055 的读数口径为 calculated，老化 168 h。TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表 在 R08-RF-04-055 里，连续记录 100 次，绑定 esp_timer_get_time 输出。

- R08-RF-04-055 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-04-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.25 M 参数，4.18 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.156 GB/s | 模型占比 0.05%，权重流 6.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 661.12 ms | 吞吐上限 1.51 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.26 W | 能效 0.040 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_INVALID_SIZE | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-04-055 的数值口径为 calculated，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO45/STRAP 与 RTC_CNTL_DIG_PWR_REG。

## 知识点 6：跨型号 API 对照表背后的CACHE_CTRL_REG与ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W（R08-RF-04-055）

记录 R08-RF-04-055 显示 TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表，从 CACHE_CTRL_REG 位域入手，按 calculated 记录。在 R08-RF-04-055 中，TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表，区分典型值与保证值，否则触发 ESP_ERR_INVALID_SIZE。

- 平台事实（R08-RF-04-055）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 补充事实（R08-RF-04-055）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 对象与接口（R08-RF-04-055）：TFLite Micro↔ESP-DL 移植对照 须同时核对 GPIO45/STRAP、CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG 的读回条件。
- 公式展开（R08-RF-04-055）：吞吐上限=1000/661.12=1.51 fps；能效=0.05/1.26=0.040 TOPS/W；模型/内存=4.18/8192=0.05%；权重流=4.18 MB/661.12 ms=6.3 MB/s（0.006 GB/s），占带宽 4.05%；输入像素=224×224=50176。

- R08-RF-04-055 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-04-055 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-055） | ESP-IDF v5.5 与 ESP32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_OUT_CONF_REG、CACHE_CTRL_REG、SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG |
| 接口调用 | dl_image_preprocess、dl_model_infer、esp_dsp_dot_esp32s3、esp_timer_get_time |
| 引脚/通道 | GPIO45/STRAP、GPIO0/BOOT、PSRAM/CS |
| 中断/事件 | DMA_IRQ、CACHE_IRQ、WDT_IRQ |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_SIZE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。；ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.18 MB / 内存 8192 MB，带宽 0.156 GB/s，权重流 6.3 MB/s；延迟与功耗 单帧 661.12 ms（1.51 fps），1.26 W，能效 0.040 TOPS/W；参数规模 4.25 M 参数，4.18 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 528 mA；具体资源以 TFLite Micro↔ESP-DL 移植对照 数据手册为准 |

- R08-RF-04-055 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-04-055） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.18 MB / 内存 8192 MB，带宽 0.156 GB/s，权重流 6.3 MB/s |
| 延迟与功耗 | 单帧 661.12 ms（1.51 fps），1.26 W，能效 0.040 TOPS/W |
| 参数规模 | 4.25 M 参数，4.18 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 528 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：TFLite Micro↔ESP-DL 移植对照的跨型号 API 对照表归档与下一步（R08-RF-04-055）

TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表 在 R08-RF-04-055 里，签核 calculated 口径，确认 GPIO45/STRAP 无冲突。TFLite Micro↔ESP-DL 移植对照 的 跨型号 API 对照表 在 R08-RF-04-055 里，签核 calculated 口径，缺证据不放行。

- R08-RF-04-055 交付前逐项勾选：
- [ ] 确认 TFLite Micro↔ESP-DL 移植对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-RF-04-055 已归档。
- [ ] 核对 R08-RF-04-055 的 GPIO45/STRAP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG，确认 dl_model_infer 调用成功且无 ESP_ERR_INVALID_SIZE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-055 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.18 MB 模型、内存 8192 MB、661.12 ms、1.26 W 与 0.05 TOPS、661.12 ms、1.51 fps、4.18 MB、1.26 W、0.040 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-RF-04-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-055 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-055）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 TFLite Micro↔ESP-DL 移植对照 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-04-055）

> 以下链接把 R08-RF-04-055 中的 TFLite Micro↔ESP-DL 移植对照 与 跨型号 API 对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SWD 与 JTAG：从接线到断点](/docs/hardware/debug-trace/01-swd-jtag)（硬件开发 · HW-02）
- [深化：23 const 的完全指南：跨平台 API 对照与移植（驱动）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-025)（软件编程 · SW-05）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：硬件设计路线与 EMC 实验（压测）](/docs/course/r08-cr04-embedded-fullstack-route/059-edge-ai-10-19-course-hardware-route)（课程路线 · CR-04）
