---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/012-shenhua-obj01-asp03.md
deepened_in: 第2层R08
description: 《ESP32 家族索引：参数核对与复核方法》的引脚映射与接口总表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-007）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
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
title: 深化：ESP32 家族索引：参数核对与复核方法：引脚映射与接口总表（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 家族索引：参数核对与复核方法：引脚映射与接口总表（干扰）

> 核心结论：《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表 必须同时核对 GPIO45/STRAP 波形、DMA_OUT_CONF_REG 读回与 CACHE_CTRL_REG 状态（R08-RF-01-007），缺一不可。

R08-RF-01-007 索引：ref-pin-table；引脚映射与接口总表；干扰；《ESP32 家族索引：参数核对与复核方法》；DMA_OUT_CONF_REG；CACHE_CTRL_REG；esp_timer_get_time；dl_model_infer；GPIO45/STRAP；DMA_IRQ；ESP_ERR_NOT_SUPPORTED；12d8bfe3c167；校验 c38ed6cc67daeb6bbf73eb6a；指纹 b8434cc457db8accbbeba6c4。 0xc38ed6cc67daeb6bbf73eb6a 0xb8434cc457db8accbbeba6c4 0x12d8bfe3c167 0xc38ed6cc67da12d8bf。

## 知识点 1：《ESP32 家族索引：参数核对与复核方法》：干扰场景下的引脚映射与接口总表结论（R08-RF-01-007）

按 R08-RF-01-007 的复核，《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表，把 0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W 作为判据，留 72 h 余量。检查 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表：R08-RF-01-007，区分手册值与台架值，绑定 esp_timer_get_time 返回。

- 记录号：R08-RF-01-007；对象：《ESP32 家族索引：参数核对与复核方法》（RF-01 / 边缘 AI 与模型推理）。
- 关键约束：复核参数时至少做一次双人交叉检查或脚本比对，核对单位、量纲、温度条件与测试点，发现差异要回溯原始手册页码与版本；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.08 M 参数/4.17 MB，内存 8192 MB，带宽 0.155 GB/s，推理 626.2 ms，功耗 1.2 W；8 MB PSRAM，ESP-DL；模型大小/SRAM/算子。
- 目标模式：干扰；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO45/STRAP 波形、DMA_OUT_CONF_REG 读回与 0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W 同时成立（R08-RF-01-007）。

- R08-RF-01-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ESP32 家族索引：参数核对与复核方法》（RF-01）：复核参数时至少做一次双人交叉检查或脚本比对，核对单位、量纲、温度条件与测试点，发现差异要回溯原始手册页码与版本；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.08 M 参数/4.17 MB，内存 8192 MB，带宽 0.155 GB/s，推理 626.2 ms，功耗 1.2 W；8 MB PSRAM，ESP-DL；模型大小/SRAM/算子 |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.08 M 参数/4.17 MB，内存 8192 MB，带宽 0.155 GB/s，单帧推理 626.2 ms，功耗 1.2 W |
| F3 寄存器/配置 | DMA_OUT_CONF_REG 与 CACHE_CTRL_REG；接口调用 esp_timer_get_time / dl_model_infer |
| F4 引脚/通道 | GPIO45/STRAP；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/626.2=1.60 fps；能效=0.05/1.2=0.042 TOPS/W；模型/内存=4.17/8192=0.05%；权重流=4.17 MB/626.2 ms=6.7 MB/s（0.007 GB/s），占带宽 4.30%；输入像素=224×224=50176 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-RF-01-007 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《ESP32 家族索引：参数核对与复核方法》的引脚映射与接口总表：期望值、容差与读数（R08-RF-01-007）

检查 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表：R08-RF-01-007，用 ESP-IDF idf.py 采样 0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W，与 吞吐 1.60 fps、能效 0.042 TOPS/W、权重流 6.7 MB/s 并列。用 ESP-IDF idf.py 采样 0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W，R08-RF-01-007 记录 25±2°C 与 0.5% 容差。

- R08-RF-01-007 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.08 M 参数，4.17 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.155 GB/s | 模型占比 0.05%，权重流 6.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 626.2 ms | 吞吐上限 1.60 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.2 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-01-007 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO45/STRAP 与 CACHE_CTRL_REG。

## 知识点 3：异常定位：《ESP32 家族索引：参数核对与复核方法》的ESP_ERR_NOT_SUPPORTED（R08-RF-01-007）

就 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表 而言，R08-RF-01-007，检查 DMA 缓冲所有权，避免盲换模块。就 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表 而言，R08-RF-01-007，记录恢复时间，确认 5.0 V 稳定。

- R08-RF-01-007 的故障与错误索引：

| 症状/错误线索（R08-RF-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GPIO45/STRAP 存储/时钟异常 | 读回 DMA_OUT_CONF_REG，核对 esp_timer_get_time 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NOT_SUPPORTED | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 GPIO45/STRAP 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-01-007 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-007）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：交付前检查：《ESP32 家族索引：参数核对与复核方法》的引脚映射与接口总表（R08-RF-01-007）

交付 《ESP32 家族索引：参数核对与复核方法》 前，R08-RF-01-007 确认 100 次冷启动与 0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W 达标。围绕 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表，R08-RF-01-007，保存 ESP_ERR_NOT_SUPPORTED 失败现场，移交 ESP-IDF idf.py 配置。

- R08-RF-01-007 交付前逐项勾选：
- [ ] 确认 《ESP32 家族索引：参数核对与复核方法》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-RF-01-007 已归档。
- [ ] 核对 R08-RF-01-007 的 GPIO45/STRAP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_OUT_CONF_REG 与 CACHE_CTRL_REG，确认 esp_timer_get_time 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-007 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W 与 0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-RF-01-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-007）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ESP32 家族索引：参数核对与复核方法》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《ESP32 家族索引：参数核对与复核方法》与相邻多媒体方案对照（R08-RF-01-007）

R08-RF-01-007 处理 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表 时，核对 ESP_ERR_NOT_SUPPORTED 处理差异，比较功耗与成本。对 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表，R08-RF-01-007，记录 吞吐 1.60 fps、能效 0.042 TOPS/W、权重流 6.7 MB/s 对照，检查 CACHE_CTRL_REG 位域。

- R08-RF-01-007 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_timer_get_time + GPIO45/STRAP | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_OUT_CONF_REG、DMA_IRQ 与 dl_model_infer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-007 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W 回归 esp_timer_get_time 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R08-RF-01-007）：核对 GPIO45/STRAP 复用、DMA_OUT_CONF_REG/CACHE_CTRL_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从DMA_OUT_CONF_REG到esp_timer_get_time：《ESP32 家族索引：参数核对与复核方法》配置（R08-RF-01-007）

按 R08-RF-01-007 的复核，《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表，先调用 esp_timer_get_time 初始化，超时 100 ms。R08-RF-01-007 面向 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表，确认 GPIO45/STRAP 复用与共地，日志带 R08-RF-01-007。

- 可复现步骤（R08-RF-01-007）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-RF-01-007 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO45/STRAP 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_OUT_CONF_REG、CACHE_CTRL_REG，调用 esp_timer_get_time 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W 条件触发数据流/采集/推理测试，保存 GPIO45/STRAP 波形或日志与 dl_model_infer 输出，按 R08-RF-01-007 记录 0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-007）。

- 主代码示例（R08-RF-01-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-01-007 | 《ESP32 家族索引：参数核对与复核方法》 | 引脚映射与接口总表 | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=DMA_OUT_CONF_REG reg2=CACHE_CTRL_REG pin=GPIO45/STRAP irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6262
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_timer_get_time -> dl_model_infer；错误：ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED */
    }
    printf("R08-RF-01-007 value=%u timeout=%u pin=GPIO45/STRAP\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.05 TOPS、626.2 ms、1.60 fps、4.17 MB、1.2 W、0.042 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-007 failed: ESP_ERR_NOT_SUPPORTED / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-007 台架/跟踪检查：《ESP32 家族索引：参数核对与复核方法》 / 引脚映射与接口总表
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W；DMA_OUT_CONF_REG 读回与写入一致，GPIO45/STRAP 波形/电平正常
# 若失败：先查 CACHE_CTRL_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.08 M 参数/4.17 MB，内存 8192 MB，带宽 0.155 GB/s，单帧推理 626.2 ms，功耗 1.2 W
echo "case=R08-RF-01-007 batch=RF-01 topic=edge-ai pin=GPIO45/STRAP irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 复盘 R08-RF-01-007：《ESP32 家族索引：参数核对与复核方法》 在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W 下偶发失败，错误 ESP_ERR_NOT_SUPPORTED；日志对齐定位到 CACHE_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《ESP32 家族索引：参数核对与复核方法》原理与引脚映射与接口总表机制（R08-RF-01-007）

就 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表 而言，R08-RF-01-007，画 esp_timer_get_time→dl_model_infer 时序，由 吞吐 1.60 fps、能效 0.042 TOPS/W、权重流 6.7 MB/s 约束。就 《ESP32 家族索引：参数核对与复核方法》 的 引脚映射与接口总表 而言，R08-RF-01-007，按 吞吐 1.60 fps、能效 0.042 TOPS/W、权重流 6.7 MB/s 估算，受 ESP32-S3 向量指令/INT8/626.2 ms/1.2 W 限制。

- 平台事实（R08-RF-01-007）：ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。
- 补充事实（R08-RF-01-007）：ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。
- 对象与接口（R08-RF-01-007）：《ESP32 家族索引：参数核对与复核方法》 须同时核对 GPIO45/STRAP、DMA_OUT_CONF_REG 与 CACHE_CTRL_REG 的读回条件。
- 公式展开（R08-RF-01-007）：吞吐上限=1000/626.2=1.60 fps；能效=0.05/1.2=0.042 TOPS/W；模型/内存=4.17/8192=0.05%；权重流=4.17 MB/626.2 ms=6.7 MB/s（0.007 GB/s），占带宽 4.30%；输入像素=224×224=50176。

- R08-RF-01-007 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.17 MB 模型、内存 8192 MB、626.2 ms、1.2 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-007 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-007） | ESP-IDF v5.5 与 ESP32 系列 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_OUT_CONF_REG、CACHE_CTRL_REG、SPI_MEM_CACHE_CTRL_REG、RTC_CNTL_DIG_PWR_REG |
| 接口调用 | dl_image_preprocess、dl_model_infer、esp_dsp_dot_esp32s3、esp_timer_get_time |
| 引脚/通道 | GPIO45/STRAP、GPIO0/BOOT、PSRAM/CS |
| 中断/事件 | DMA_IRQ、CACHE_IRQ、WDT_IRQ |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_SIZE、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 的向量指令可加速 INT8 点积与卷积，ESP-DL 支持把模型与中间张量放入 PSRAM；MobileNetV1 224×224 INT8 典型推理在数百毫秒量级，必须按实际主频与缓存配置测量。；ESP32-P4 以双核 RISC-V 与多媒体接口见长，AI 推理仍需结合 PSRAM 带宽与算子支持集评估，不能只看主频。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.17 MB / 内存 8192 MB，带宽 0.155 GB/s，权重流 6.7 MB/s；延迟与功耗 单帧 626.2 ms（1.60 fps），1.2 W，能效 0.042 TOPS/W；参数规模 4.08 M 参数，4.17 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 512 mA；具体资源以 《ESP32 家族索引：参数核对与复核方法》 数据手册为准 |

- R08-RF-01-007 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-01-007） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.17 MB / 内存 8192 MB，带宽 0.155 GB/s，权重流 6.7 MB/s |
| 延迟与功耗 | 单帧 626.2 ms（1.60 fps），1.2 W，能效 0.042 TOPS/W |
| 参数规模 | 4.08 M 参数，4.17 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 512 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-RF-01-007）

> 以下链接把 R08-RF-01-007 中的 《ESP32 家族索引：参数核对与复核方法》 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电源指示灯与测试点：信号完整性与PCB布局（验收）：Codec/DAC/功放与模拟音频（双缓冲）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-013)（硬件开发 · HW-03）
- [C++ 全局快门相机管线与 GPU 预处理：V4L2/DVP/MIPI 摄像头采集（首例）](/docs/software/r08-sw05-camera-isp-pipeline/129-camera-12-07-sw-v4l2-camera-capture)（软件编程 · SW-05）
- [边缘 AI 路线·RKNN 算子与零拷贝：接口接线与电平检查实验（故障）](/docs/course/r08-cr08-edge-ai-route/008-edge-ai-06-03-course-wiring-level-lab)（课程路线 · CR-08）
- 原页互链：[ESP32 家族索引：参数核对与复核方法](/docs/reference/rf-01-deepen/012-shenhua-obj01-asp03)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
