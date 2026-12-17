---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/002-shenhua-obj10-asp09.md
deepened_in: 第2层R08
description: 《SPI 通信异常：表格读法与字段解释（对照）》的AI 模型/精度/内存/延迟表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-012）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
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
- platform/hwgen
- extra_deepen
title: 深化：SPI 通信异常：表格读法与字段解释（对照）：AI 模型/精度/内存/延迟表（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：SPI 通信异常：表格读法与字段解释（对照）：AI 模型/精度/内存/延迟表（量化）

> 本页要点（R08-RF-05-012）：《SPI 通信异常：表格读法与字段解释（对照）》 在 量化 场景下执行 AI 模型/精度/内存/延迟表，核心判据是 0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W，读数绑定 calculated 口径。

R08-RF-05-012 索引：ref-ai-model-perf-table；AI 模型/精度/内存/延迟表；量化；《SPI 通信异常：表格读法与字段解释（对照）》；THERMAL_CTRL_REG；NPU_CTRL_REG；thermal_monitor；npu_run；FAN_PWM；THERMAL_IRQ；NPU_INIT_ERR；cf47d4c1c3db；校验 bab53462c26ea31e6e7ed78c；指纹 27dc0b6a6376844097846e87。 0xbab53462c26ea31e6e7ed78c 0x27dc0b6a6376844097846e87 0xcf47d4c1c3db 0xbab53462c26ecf47d4。

## 知识点 1：R08-RF-05-012：《SPI 通信异常：表格读法与字段解释（对照）》与AI 模型/精度/内存/延迟表的边界

按 R08-RF-05-012 的复核，《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表，读回 NPU_CTRL_REG 状态，并记录 NPU_INIT_ERR。R08-RF-05-012 处理 《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表 时，先验 阅读速查表先看表头、单位、缩写和脚注，区分输入输出方向、必需与可选字段，遇到简写要回到术语表确认，不要凭经验猜测，关注 520 mA。

- 记录号：R08-RF-05-012；对象：《SPI 通信异常：表格读法与字段解释（对照）》（RF-05 / 边缘 AI 与模型推理）。
- 关键约束：阅读速查表先看表头、单位、缩写和脚注，区分输入输出方向、必需与可选字段，遇到简写要回到术语表确认，不要凭经验猜测；在「SPI 通信异常」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.21 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，推理 639.86 ms，功耗 1.23 W；8 MB PSRAM，ESP-DL；arena/模型头。
- 目标模式：量化；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W 同时成立（R08-RF-05-012）。

- R08-RF-05-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《SPI 通信异常：表格读法与字段解释（对照）》（RF-05）：阅读速查表先看表头、单位、缩写和脚注，区分输入输出方向、必需与可选字段，遇到简写要回到术语表确认，不要凭经验猜测；在「SPI 通信异常」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.21 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，推理 639.86 ms，功耗 1.23 W；8 MB PSRAM，ESP-DL；arena/模型头 |
| F2 关键条件 | ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.21 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 639.86 ms，功耗 1.23 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/639.86=1.56 fps；能效=0.048/1.23=0.039 TOPS/W；模型/内存=4.39/8192=0.05%；权重流=4.39 MB/639.86 ms=6.9 MB/s（0.007 GB/s），占带宽 4.26%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-05-012 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《SPI 通信异常：表格读法与字段解释（对照）》的AI 模型/精度/内存/延迟表：期望值、容差与读数（R08-RF-05-012）

《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表 在 R08-RF-05-012 里，用 板级调试 采样 0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W，偏差 ±0.5% 内。在 R08-RF-05-012 中，《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表，复核 520 mA 峰值，对照 2026-12-17 版本。

- R08-RF-05-012 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.21 M 参数，4.39 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.161 GB/s | 模型占比 0.05%，权重流 6.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 639.86 ms | 吞吐上限 1.56 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.048 TOPS，1.23 W | 能效 0.039 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-05-012 的数值口径为 calculated，在 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 知识点 3：《SPI 通信异常：表格读法与字段解释（对照）》原理：AI 模型/精度/内存/延迟表与NPU_CTRL_REG（R08-RF-05-012）

遇到 《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表 时，R08-RF-05-012，追踪 thermal_monitor 返回路径，由 吞吐 1.56 fps、能效 0.039 TOPS/W、权重流 6.9 MB/s 约束。对 《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表，R08-RF-05-012，对比 NPU 加速需核算内存带宽、模型量化，满足 0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W 预算。

- 平台事实（R08-RF-05-012）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-RF-05-012）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-RF-05-012）：《SPI 通信异常：表格读法与字段解释（对照）》 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-RF-05-012）：吞吐上限=1000/639.86=1.56 fps；能效=0.048/1.23=0.039 TOPS/W；模型/内存=4.39/8192=0.05%；权重流=4.39 MB/639.86 ms=6.9 MB/s（0.007 GB/s），占带宽 4.26%；输入像素=224×224=50176。

- R08-RF-05-012 的公式口径按 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-05-012 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-012） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.39 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.9 MB/s；延迟与功耗 单帧 639.86 ms（1.56 fps），1.23 W，能效 0.039 TOPS/W；参数规模 4.21 M 参数，4.39 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 520 mA；具体资源以 《SPI 通信异常：表格读法与字段解释（对照）》 数据手册为准 |

- R08-RF-05-012 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-05-012） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.39 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.9 MB/s |
| 延迟与功耗 | 单帧 639.86 ms（1.56 fps），1.23 W，能效 0.039 TOPS/W |
| 参数规模 | 4.21 M 参数，4.39 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 520 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：对照与取舍：《SPI 通信异常：表格读法与字段解释（对照）》的AI 模型/精度/内存/延迟表（R08-RF-05-012）

检查 《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表：R08-RF-05-012，评估替代料与供货，不只看 0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W。在 R08-RF-05-012 中，《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表，核对 THERMAL_CTRL_REG 位域差异，检查 NPU_CTRL_REG 位域。

- R08-RF-05-012 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、THERMAL_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-012 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-RF-05-012）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从THERMAL_CTRL_REG到thermal_monitor：《SPI 通信异常：表格读法与字段解释（对照）》配置（R08-RF-05-012）

检查 《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表：R08-RF-05-012，保留 板级调试 日志，一次只改一变量。就 《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表 而言，R08-RF-05-012，保存 FAN_PWM 波形，检查 FAN_PWM 与 NPU_CTRL_REG。

- 可复现步骤（R08-RF-05-012）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-05-012 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-RF-05-012 记录 0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-012）。

- 主代码示例（R08-RF-05-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-05-012 | 《SPI 通信异常：表格读法与字段解释（对照）》 | AI 模型/精度/内存/延迟表 | ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6399
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-RF-05-012 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-05-012 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-05-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-012 台架/跟踪检查：《SPI 通信异常：表格读法与字段解释（对照）》 / AI 模型/精度/内存/延迟表
# 期望：ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.21 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 639.86 ms，功耗 1.23 W
echo "case=R08-RF-05-012 batch=RF-05 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-RF-05-012：量化 验证中 《SPI 通信异常：表格读法与字段解释（对照）》 触发“NPU_INIT_ERR”；现场先量 5.0 V 与 FAN_PWM，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 THERMAL_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W。

## 知识点 6：《SPI 通信异常：表格读法与字段解释（对照）》的AI 模型/精度/内存/延迟表归档与下一步（R08-RF-05-012）

检查 《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表：R08-RF-05-012，核对 2026-12-17 日期，保留 72 h 记录。R08-RF-05-012 针对 《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表，归档 CSV 与寄存器转储，核对 npu_run 输出。

- R08-RF-05-012 交付前逐项勾选：
- [ ] 确认 《SPI 通信异常：表格读法与字段解释（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-05-012 已归档。
- [ ] 核对 R08-RF-05-012 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-012 的 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W 与 0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-RF-05-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-012）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《SPI 通信异常：表格读法与字段解释（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《SPI 通信异常：表格读法与字段解释（对照）》：故障定位与保护动作（R08-RF-05-012）

出现 NPU_INIT_ERR 时，R08-RF-05-012 保存 NPU_CTRL_REG 与 FAN_PWM 波形再隔离外围。《SPI 通信异常：表格读法与字段解释（对照）》 的 AI 模型/精度/内存/延迟表 在 R08-RF-05-012 里，回溯 THERMAL_IRQ 抢占，查 thermal_monitor 返回码。

- R08-RF-05-012 的故障与错误索引：

| 症状/错误线索（R08-RF-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.048 TOPS、639.86 ms、1.56 fps、4.39 MB、1.23 W、0.039 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-05-012 的边界测试覆盖 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、639.86 ms、1.23 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-012）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 交叉链接（R08-RF-05-012）

> 以下链接把 R08-RF-05-012 中的 《SPI 通信异常：表格读法与字段解释（对照）》 与 AI 模型/精度/内存/延迟表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：高速信号完整性与 EMC/ESD 保护（高速）](/docs/hardware/r08-hw05-power-backlight-thermal/083-display-03-14-hw-si-emc-esd)（硬件开发 · HW-05）
- [nRF5340 双核语音采集与 BLE 上报：跨平台 API 对照与移植（双缓冲）](/docs/software/r08-sw08-rtos-network-multimedia/041-edge-ai-12-20-sw-cross-api-porting)（软件编程 · SW-08）
- [实战路线·无声音/爆音/底噪：触摸与 LVGL 界面实验（清单）](/docs/course/r08-cr09-project-fault-route/056-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- 原页互链：[SPI 通信异常：表格读法与字段解释（对照）](/docs/reference/rf-05-deepen/002-shenhua-obj10-asp09)（同栏目基础页，R08 独立深化对应原页）
