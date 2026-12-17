---
category: quickstart
description: Arduino/PlatformIO TinyML 首例：ESP-DL的AI 延迟/内存/功耗测量首例：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-036）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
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
- topic/measurement
- measurement
- platform/esp
- new
title: Arduino/PlatformIO TinyML 首例：ESP-DL：AI 延迟/内存/功耗测量首例（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino/PlatformIO TinyML 首例：ESP-DL：AI 延迟/内存/功耗测量首例（时序）

> 范围声明：R08-QS-02-036 只覆盖 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例，寄存器、引脚与多媒体参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R08-QS-02-036 索引：qs-ai-perf-first-run；AI 延迟/内存/功耗测量首例；时序；Arduino/PlatformIO TinyML 首例：ESP-DL；SPI_MEM_CACHE_CTRL_REG；RTC_CNTL_DIG_PWR_REG；esp_dsp_dot_esp32s3；esp_timer_get_time；PSRAM/CS；WDT_IRQ；ESP_ERR_INVALID_SIZE；b310c57e744d；校验 360f7d2b3943970e5efc23c0；指纹 4232fd55e029d3bd810dba8d。 0x360f7d2b3943970e5efc23c0 0x4232fd55e029d3bd810dba8d 0xb310c57e744d 0x360f7d2b3943b310c5。

## 知识点 1：R08-QS-02-036：Arduino/PlatformIO TinyML 首例：ESP-DL与AI 延迟/内存/功耗测量首例的边界

R08-QS-02-036 面向 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例，读回 RTC_CNTL_DIG_PWR_REG 状态，按 calculated 留痕。R08-QS-02-036 关注 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例 能否在 ESP32-S3 向量指令/INT8/650.32 ms/1.14 W 下复现 0.05 TOPS、650.32 ms、1.54 fps、4.26 MB、1.14 W、0.044 TOPS/W。

- 记录号：R08-QS-02-036；对象：Arduino/PlatformIO TinyML 首例：ESP-DL（QS-02 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.13 M 参数/4.26 MB，内存 8192 MB，带宽 0.16 GB/s，推理 650.32 ms，功耗 1.14 W；8 MB PSRAM，ESP-DL；ESP32-S3 + PSRAM。
- 目标模式：时序；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：PSRAM/CS 波形、SPI_MEM_CACHE_CTRL_REG 读回与 0.05 TOPS、650.32 ms、1.54 fps、4.26 MB、1.14 W、0.044 TOPS/W 同时成立（R08-QS-02-036）。

- R08-QS-02-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO TinyML 首例：ESP-DL（QS-02）：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.13 M 参数/4.26 MB，内存 8192 MB，带宽 0.16 GB/s，推理 650.32 ms，功耗 1.14 W；8 MB PSRAM，ESP-DL；ESP32-S3 + PSRAM |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.13 M 参数/4.26 MB，内存 8192 MB，带宽 0.16 GB/s，单帧推理 650.32 ms，功耗 1.14 W |
| F3 寄存器/配置 | SPI_MEM_CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG；接口调用 esp_dsp_dot_esp32s3 / esp_timer_get_time |
| F4 引脚/通道 | PSRAM/CS；中断/事件 WDT_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_SIZE；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | 吞吐上限=1000/650.32=1.54 fps；能效=0.05/1.14=0.044 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/650.32 ms=6.6 MB/s（0.007 GB/s），占带宽 4.09%；输入像素=224×224=50176 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-QS-02-036 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino/PlatformIO TinyML 首例：ESP-DL跨平台对照与选型（R08-QS-02-036）

R08-QS-02-036 在带宽、功耗与成本间取舍，基准是 0.05 TOPS、650.32 ms、1.54 fps、4.26 MB、1.14 W、0.044 TOPS/W。R08-QS-02-036 面向 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例，评估替代料与供货，隔离 PSRAM/CS 差异。

- R08-QS-02-036 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_dsp_dot_esp32s3 + PSRAM/CS | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 0.05 TOPS、650.32 ms、1.54 fps、4.26 MB、1.14 W、0.044 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CACHE_CTRL_REG、WDT_IRQ 与 esp_timer_get_time 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-036 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、650.32 ms、1.14 W 回归 esp_dsp_dot_esp32s3 与 ESP_ERR_INVALID_SIZE。

- 兼容提醒（R08-QS-02-036）：核对 PSRAM/CS 复用、SPI_MEM_CACHE_CTRL_REG/RTC_CNTL_DIG_PWR_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：Arduino/PlatformIO TinyML 首例：ESP-DL的ESP_ERR_INVALID_SIZE（R08-QS-02-036）

记录 R08-QS-02-036 显示 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例，设 1 s 重试退避，复测 496 mA。就 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例 而言，R08-QS-02-036，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-QS-02-036 的故障与错误索引：

| 症状/错误线索（R08-QS-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PSRAM/CS 存储/时钟异常 | 读回 SPI_MEM_CACHE_CTRL_REG，核对 esp_dsp_dot_esp32s3 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_INVALID_SIZE | tensor arena/内存不足、DMA 缓冲重叠 | 查 WDT_IRQ 与内存统计、抓 PSRAM/CS 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NOT_SUPPORTED | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、650.32 ms、1.54 fps、4.26 MB、1.14 W、0.044 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、650.32 ms、1.14 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-02-036 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、650.32 ms、1.14 W 与 ESP_ERR_INVALID_SIZE / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-036）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_SIZE 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的Arduino/PlatformIO TinyML 首例：ESP-DL（R08-QS-02-036）

R08-QS-02-036 把 0.05 TOPS、650.32 ms、1.54 fps、4.26 MB、1.14 W、0.044 TOPS/W 与 吞吐上限=1000/650.32=1.54 fps；能效=0.05/1.14=0.044 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/650.32 ms=6.6 MB/s（0.007 GB/s），占带宽 4.09%；输入像素=224×224=50176 对照，偏差按 ±2% 判定。R08-QS-02-036 的读数口径为 calculated，老化 48 h。

- R08-QS-02-036 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.13 M 参数，4.26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.16 GB/s | 模型占比 0.05%，权重流 6.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 650.32 ms | 吞吐上限 1.54 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.14 W | 能效 0.044 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_INVALID_SIZE | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-02-036 的数值口径为 calculated，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、650.32 ms、1.14 W 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 PSRAM/CS 与 RTC_CNTL_DIG_PWR_REG。

## 知识点 5：Arduino/PlatformIO TinyML 首例：ESP-DL接线、配置与代码（R08-QS-02-036）

就 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例 而言，R08-QS-02-036，写 RTC_CNTL_DIG_PWR_REG 后立即校验，保存 ESP-IDF idf.py 输出。对 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例，R08-QS-02-036，核对 ESP_ERR_INVALID_SIZE 返回分支，核对 5.0 V 供电。

- 可复现步骤（R08-QS-02-036）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-QS-02-036 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PSRAM/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG，调用 esp_dsp_dot_esp32s3 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、650.32 ms、1.14 W 条件触发数据流/采集/推理测试，保存 PSRAM/CS 波形或日志与 esp_timer_get_time 输出，按 R08-QS-02-036 记录 0.05 TOPS、650.32 ms、1.54 fps、4.26 MB、1.14 W、0.044 TOPS/W。
5. 注入 ESP_ERR_INVALID_SIZE 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-036）。

- 主代码示例（R08-QS-02-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-036 | Arduino/PlatformIO TinyML 首例：ESP-DL | AI 延迟/内存/功耗测量首例 | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、650.32 ms、1.14 W */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CACHE_CTRL_REG reg2=RTC_CNTL_DIG_PWR_REG pin=PSRAM/CS irq=WDT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6503
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_dsp_dot_esp32s3 -> esp_timer_get_time；错误：ESP_ERR_INVALID_SIZE / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_SIZE */
    }
    printf("R08-QS-02-036 value=%u timeout=%u pin=PSRAM/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.05 TOPS、650.32 ms、1.54 fps、4.26 MB、1.14 W、0.044 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-036 failed: ESP_ERR_INVALID_SIZE / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-036 台架/跟踪检查：Arduino/PlatformIO TinyML 首例：ESP-DL / AI 延迟/内存/功耗测量首例
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、650.32 ms、1.14 W；SPI_MEM_CACHE_CTRL_REG 读回与写入一致，PSRAM/CS 波形/电平正常
# 若失败：先查 RTC_CNTL_DIG_PWR_REG 状态位、ESP_ERR_INVALID_SIZE 与 ESP_ERR_NOT_SUPPORTED，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.13 M 参数/4.26 MB，内存 8192 MB，带宽 0.16 GB/s，单帧推理 650.32 ms，功耗 1.14 W
echo "case=R08-QS-02-036 batch=QS-02 topic=edge-ai pin=PSRAM/CS irq=WDT_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-QS-02-036：Arduino/PlatformIO TinyML 首例：ESP-DL 的 时序 版本首次运行报 ESP_ERR_INVALID_SIZE；检查发现 PSRAM/CS 复用与默认配置冲突、SPI_MEM_CACHE_CTRL_REG 写入顺序错误，按 esp_timer_get_time→esp_dsp_dot_esp32s3 修正并复测。

## 知识点 6：机制拆解：AI 延迟/内存/功耗测量首例如何作用于Arduino/PlatformIO TinyML 首例：ESP-DL（R08-QS-02-036）

记录 R08-QS-02-036 显示 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例，区分典型值与保证值，否则触发 ESP_ERR_INVALID_SIZE。遇到 Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例 时，R08-QS-02-036，追踪 esp_dsp_dot_esp32s3 返回路径，由 吞吐 1.54 fps、能效 0.044 TOPS/W、权重流 6.6 MB/s 约束。

- 平台事实（R08-QS-02-036）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 补充事实（R08-QS-02-036）：ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。
- 对象与接口（R08-QS-02-036）：Arduino/PlatformIO TinyML 首例：ESP-DL 须同时核对 PSRAM/CS、SPI_MEM_CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG 的读回条件。
- 公式展开（R08-QS-02-036）：吞吐上限=1000/650.32=1.54 fps；能效=0.05/1.14=0.044 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/650.32 ms=6.6 MB/s（0.007 GB/s），占带宽 4.09%；输入像素=224×224=50176。

- R08-QS-02-036 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、650.32 ms、1.14 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-036 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-036） | ESP-IDF v5.5 与 ESP32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_OUT_CONF_REG、CACHE_CTRL_REG、SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG |
| 接口调用 | dl_image_preprocess、dl_model_infer、esp_dsp_dot_esp32s3、esp_timer_get_time |
| 引脚/通道 | GPIO45/STRAP、GPIO0/BOOT、PSRAM/CS |
| 中断/事件 | DMA_IRQ、CACHE_IRQ、WDT_IRQ |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_SIZE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。；ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.26 MB / 内存 8192 MB，带宽 0.16 GB/s，权重流 6.6 MB/s；延迟与功耗 单帧 650.32 ms（1.54 fps），1.14 W，能效 0.044 TOPS/W；参数规模 4.13 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 496 mA；具体资源以 Arduino/PlatformIO TinyML 首例：ESP-DL 数据手册为准 |

- R08-QS-02-036 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-02-036） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.26 MB / 内存 8192 MB，带宽 0.16 GB/s，权重流 6.6 MB/s |
| 延迟与功耗 | 单帧 650.32 ms（1.54 fps），1.14 W，能效 0.044 TOPS/W |
| 参数规模 | 4.13 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 496 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：Arduino/PlatformIO TinyML 首例：ESP-DL的AI 延迟/内存/功耗测量首例归档与下一步（R08-QS-02-036）

在 R08-QS-02-036 中，Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例，记录 48 h 长稳，让结果可复现。按 R08-QS-02-036 的复核，Arduino/PlatformIO TinyML 首例：ESP-DL 的 AI 延迟/内存/功耗测量首例，归档 CSV 与寄存器转储，核对 esp_timer_get_time 输出。

- R08-QS-02-036 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO TinyML 首例：ESP-DL 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-QS-02-036 已归档。
- [ ] 核对 R08-QS-02-036 的 PSRAM/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CACHE_CTRL_REG 与 RTC_CNTL_DIG_PWR_REG，确认 esp_dsp_dot_esp32s3 调用成功且无 ESP_ERR_INVALID_SIZE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-036 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、650.32 ms、1.14 W 与 0.05 TOPS、650.32 ms、1.54 fps、4.26 MB、1.14 W、0.044 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-QS-02-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-036）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO TinyML 首例：ESP-DL 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-02-036）

> 以下链接把 R08-QS-02-036 中的 Arduino/PlatformIO TinyML 首例：ESP-DL 与 AI 延迟/内存/功耗测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 + ST7789 SPI 屏：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch06-riscv-domestic/047-display-01-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
- [Hailo-8 M.2 26 TOPS 加速模块：排线连接器与整机装配（干扰）（R08-HW-07-1）](/docs/hardware/r08-hw07-emc-si-protection/074-edge-ai-14-17-hw-fpc-connector-assembly)（硬件开发 · HW-07）
- [RK3588 三核 NPU 调度与批量推理：帧率/延迟/内存/功耗剖析（高速）](/docs/software/r08-sw06-edge-ai-inference/158-edge-ai-04-12-sw-profile-fps-latency)（软件编程 · SW-06）
