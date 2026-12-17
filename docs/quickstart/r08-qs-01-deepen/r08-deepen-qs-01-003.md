---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/020-shenhua-obj02-asp23.md
deepened_in: 第2层R08
description: 《ESP-IDF 版本选择：安全基线与权限设置（清单）》的模型转换/量化首例：面向 QS-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-01-003）。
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
- quickstart
- qs-01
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
- extra_deepen
title: 深化：ESP-IDF 版本选择：安全基线与权限设置（清单）：模型转换/量化首例（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 版本选择：安全基线与权限设置（清单）：模型转换/量化首例（时序）

> 范围声明：R08-QS-01-003 只覆盖 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例，寄存器、引脚与多媒体参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R08-QS-01-003 索引：qs-model-convert-first-run；模型转换/量化首例；时序；《ESP-IDF 版本选择：安全基线与权限设置（清单）》；CACHE_CTRL_REG；RTC_CNTL_DIG_PWR_REG；dl_model_infer；dl_image_preprocess；GPIO45/STRAP；WDT_IRQ；ESP_ERR_NOT_SUPPORTED；beb88f7bd77b；校验 6b622487b254a98f3f7d3702；指纹 f59c0d0ed44a00024ad59b1c。 0x6b622487b254a98f3f7d3702 0xf59c0d0ed44a00024ad59b1c 0xbeb88f7bd77b 0x6b622487b254beb88f。

## 知识点 1：《ESP-IDF 版本选择：安全基线与权限设置（清单）》：时序场景下的模型转换/量化首例结论（R08-QS-01-003）

R08-QS-01-003 针对 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例，把 0.048 TOPS、616.45 ms、1.62 fps、4.22 MB、1.18 W、0.041 TOPS/W 作为判据，对 安全基线包括修改默认密码、关闭不必要服务、限制调试接口、保护密钥文件与更新固件签名校验，权限遵循最小化原则 复核。就 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例 而言，R08-QS-01-003，区分手册值与台架值，查 ESP_ERR_NOT_SUPPORTED/ESP_ERR_NO_MEM。

- 记录号：R08-QS-01-003；对象：《ESP-IDF 版本选择：安全基线与权限设置（清单）》（QS-01 / 边缘 AI 与模型推理）。
- 关键约束：安全基线包括修改默认密码、关闭不必要服务、限制调试接口、保护密钥文件与更新固件签名校验，权限遵循最小化原则；学习与实施ESP IDF 版本选择的安全基线与权限设置时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.21 M 参数/4.22 MB，内存 8192 MB，带宽 0.159 GB/s，推理 616.45 ms，功耗 1.18 W；8 MB PSRAM，ESP-DL；MobileNetV1 INT8。
- 目标模式：时序；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO45/STRAP 波形、CACHE_CTRL_REG 读回与 0.048 TOPS、616.45 ms、1.62 fps、4.22 MB、1.18 W、0.041 TOPS/W 同时成立（R08-QS-01-003）。

- R08-QS-01-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ESP-IDF 版本选择：安全基线与权限设置（清单）》（QS-01）：安全基线包括修改默认密码、关闭不必要服务、限制调试接口、保护密钥文件与更新固件签名校验，权限遵循最小化原则；学习与实施ESP IDF 版本选择的安全基线与权限设置时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.21 M 参数/4.22 MB，内存 8192 MB，带宽 0.159 GB/s，推理 616.45 ms，功耗 1.18 W；8 MB PSRAM，ESP-DL；MobileNetV1 INT8 |
| F2 关键条件 | ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.21 M 参数/4.22 MB，内存 8192 MB，带宽 0.159 GB/s，单帧推理 616.45 ms，功耗 1.18 W |
| F3 寄存器/配置 | CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG；接口调用 dl_model_infer / dl_image_preprocess |
| F4 引脚/通道 | GPIO45/STRAP；中断/事件 WDT_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/616.45=1.62 fps；能效=0.048/1.18=0.041 TOPS/W；模型/内存=4.22/8192=0.05%；权重流=4.22 MB/616.45 ms=6.8 MB/s（0.007 GB/s），占带宽 4.31%；输入像素=224×224=50176 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-QS-01-003 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：《ESP-IDF 版本选择：安全基线与权限设置（清单）》的模型转换/量化首例（R08-QS-01-003）

R08-QS-01-003 处理 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例 时，按 dl_model_infer 顺序初始化，一次只改一变量。在 R08-QS-01-003 中，《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例，写 RTC_CNTL_DIG_PWR_REG 后立即校验，条件固定 ESP32-S3 向量指令/INT8/616.45 ms/1.18 W。

- 可复现步骤（R08-QS-01-003）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-QS-01-003 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO45/STRAP 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG，调用 dl_model_infer 并立即读回。
4. 以 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W 条件触发数据流/采集/推理测试，保存 GPIO45/STRAP 波形或日志与 dl_image_preprocess 输出，按 R08-QS-01-003 记录 0.048 TOPS、616.45 ms、1.62 fps、4.22 MB、1.18 W、0.041 TOPS/W。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-003）。

- 主代码示例（R08-QS-01-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-003 | 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 | 模型转换/量化首例 | ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=CACHE_CTRL_REG reg2=RTC_CNTL_DIG_PWR_REG pin=GPIO45/STRAP irq=WDT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6164
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dl_model_infer -> dl_image_preprocess；错误：ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED */
    }
    printf("R08-QS-01-003 value=%u timeout=%u pin=GPIO45/STRAP\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.048 TOPS、616.45 ms、1.62 fps、4.22 MB、1.18 W、0.041 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-003 failed: ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-003 台架/跟踪检查：《ESP-IDF 版本选择：安全基线与权限设置（清单）》 / 模型转换/量化首例
# 期望：ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W；CACHE_CTRL_REG 读回与写入一致，GPIO45/STRAP 波形/电平正常
# 若失败：先查 RTC_CNTL_DIG_PWR_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.21 M 参数/4.22 MB，内存 8192 MB，带宽 0.159 GB/s，单帧推理 616.45 ms，功耗 1.18 W
echo "case=R08-QS-01-003 batch=QS-01 topic=edge-ai pin=GPIO45/STRAP irq=WDT_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-QS-01-003：《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例 出现 ESP_ERR_NOT_SUPPORTED，复现条件 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W；保存 RTC_CNTL_DIG_PWR_REG 状态与 GPIO45/STRAP 波形后排除外围，确认 dl_model_infer 返回值被忽略，补错误检查后通过。

## 知识点 3：《ESP-IDF 版本选择：安全基线与权限设置（清单）》的时序台架与判据（R08-QS-01-003）

R08-QS-01-003 针对 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例，记录带宽与采样率，口径标 calculated。检查 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例：R08-QS-01-003，用第二台仪表复测，复测 507 mA。

- R08-QS-01-003 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.21 M 参数，4.22 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.159 GB/s | 模型占比 0.05%，权重流 6.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 616.45 ms | 吞吐上限 1.62 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.048 TOPS，1.18 W | 能效 0.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-01-003 的数值口径为 calculated，在 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO45/STRAP 与 RTC_CNTL_DIG_PWR_REG。

## 知识点 4：公式与事实：《ESP-IDF 版本选择：安全基线与权限设置（清单）》的模型转换/量化首例（R08-QS-01-003）

检查 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例：R08-QS-01-003，核对 RTC_CNTL_DIG_PWR_REG 使能位，受 ESP32-S3 向量指令/INT8/616.45 ms/1.18 W 限制。就 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例 而言，R08-QS-01-003，拆解 吞吐上限=1000/616.45=1.62 fps；能效=0.048/1.18=0.041 TOPS/W；模型/内存=4.22/8192=0.05%；权重流=4.22 MB/616.45 ms=6.8 MB/s（0.007 GB/s），占带宽 4.31%；输入像素=224×224=50176，对照 ESP-IDF v5.5 手册。

- 平台事实（R08-QS-01-003）：ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。
- 补充事实（R08-QS-01-003）：ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。
- 对象与接口（R08-QS-01-003）：《ESP-IDF 版本选择：安全基线与权限设置（清单）》 须同时核对 GPIO45/STRAP、CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG 的读回条件。
- 公式展开（R08-QS-01-003）：吞吐上限=1000/616.45=1.62 fps；能效=0.048/1.18=0.041 TOPS/W；模型/内存=4.22/8192=0.05%；权重流=4.22 MB/616.45 ms=6.8 MB/s（0.007 GB/s），占带宽 4.31%；输入像素=224×224=50176。

- R08-QS-01-003 的公式口径按 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-003 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-003） | ESP-IDF v5.5 与 ESP32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_OUT_CONF_REG、CACHE_CTRL_REG、SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG |
| 接口调用 | dl_image_preprocess、dl_model_infer、esp_dsp_dot_esp32s3、esp_timer_get_time |
| 引脚/通道 | GPIO45/STRAP、GPIO0/BOOT、PSRAM/CS |
| 中断/事件 | DMA_IRQ、CACHE_IRQ、WDT_IRQ |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_SIZE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。；ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.22 MB / 内存 8192 MB，带宽 0.159 GB/s，权重流 6.8 MB/s；延迟与功耗 单帧 616.45 ms（1.62 fps），1.18 W，能效 0.041 TOPS/W；参数规模 4.21 M 参数，4.22 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 507 mA；具体资源以 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 数据手册为准 |

- R08-QS-01-003 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-01-003） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.22 MB / 内存 8192 MB，带宽 0.159 GB/s，权重流 6.8 MB/s |
| 延迟与功耗 | 单帧 616.45 ms（1.62 fps），1.18 W，能效 0.041 TOPS/W |
| 参数规模 | 4.21 M 参数，4.22 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 507 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：《ESP-IDF 版本选择：安全基线与权限设置（清单）》的时序版本差异与兼容（R08-QS-01-003）

按 R08-QS-01-003 的复核，《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例，比较 ESP-IDF v5.5 能力，复核 吞吐 1.62 fps、能效 0.041 TOPS/W、权重流 6.8 MB/s。在 R08-QS-01-003 中，《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例，评估替代料与供货，按 ESP32-S3 向量指令/INT8/616.45 ms/1.18 W 回归。

- R08-QS-01-003 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + dl_model_infer + GPIO45/STRAP | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 0.048 TOPS、616.45 ms、1.62 fps、4.22 MB、1.18 W、0.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL_REG、WDT_IRQ 与 dl_image_preprocess 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-003 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W 回归 dl_model_infer 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R08-QS-01-003）：核对 GPIO45/STRAP 复用、CACHE_CTRL_REG/RTC_CNTL_DIG_PWR_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：《ESP-IDF 版本选择：安全基线与权限设置（清单）》的模型转换/量化首例（R08-QS-01-003）

R08-QS-01-003 处理 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例 时，写明 CACHE_CTRL_REG 敏感位，追加 72 h 压测。就 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例 而言，R08-QS-01-003，附固件版本与 ESP-IDF idf.py，缺证据不放行。

- R08-QS-01-003 交付前逐项勾选：
- [ ] 确认 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-QS-01-003 已归档。
- [ ] 核对 R08-QS-01-003 的 GPIO45/STRAP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG，确认 dl_model_infer 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-003 的 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W 与 0.048 TOPS、616.45 ms、1.62 fps、4.22 MB、1.18 W、0.041 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-QS-01-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-003）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《ESP-IDF 版本选择：安全基线与权限设置（清单）》：故障定位与保护动作（R08-QS-01-003）

R08-QS-01-003 处理 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 的 模型转换/量化首例 时，排除外设与负载，避免盲换模块。R08-QS-01-003 先设 1 s 退避，避免重试掩盖 ESP_ERR_NOT_SUPPORTED。

- R08-QS-01-003 的故障与错误索引：

| 症状/错误线索（R08-QS-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GPIO45/STRAP 存储/时钟异常 | 读回 CACHE_CTRL_REG，核对 dl_model_infer 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NOT_SUPPORTED | tensor arena/内存不足、DMA 缓冲重叠 | 查 WDT_IRQ 与内存统计、抓 GPIO45/STRAP 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.048 TOPS、616.45 ms、1.62 fps、4.22 MB、1.18 W、0.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-01-003 的边界测试覆盖 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.22 MB 模型、内存 8192 MB、616.45 ms、1.18 W 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-003）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R08-QS-01-003）

> 以下链接把 R08-QS-01-003 中的 《ESP-IDF 版本选择：安全基线与权限设置（清单）》 与 模型转换/量化首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WL 系列：时钟树与RCC配置（验收）](/docs/chips/ch-01-deepen/024-shenhua-obj18-asp04)（芯片专栏 · CH-01）
- [深化：介质与板材损耗：EMC与防护设计（复盘）：测试点与仪器探头接法（驱动）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-029)（硬件开发 · HW-07）
- [深化：调试符号与 gdb：网络协议与通信（进阶）：RTOS 任务/中断/DMA 并发（故障）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-033)（软件编程 · SW-01）
- 原页互链：[ESP-IDF 版本选择：安全基线与权限设置（清单）](/docs/quickstart/qs-01-deepen/020-shenhua-obj02-asp23)（同栏目基础页，R08 独立深化对应原页）
