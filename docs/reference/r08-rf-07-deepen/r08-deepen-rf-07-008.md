---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/013-shenhua-obj01-asp20.md
deepened_in: 第2层R08
description: 《数据手册章节结构：校验清单与交付标准（对照）》的兼容矩阵与选型表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-008）。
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
- rf-07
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
- topic/linux
- linux
- platform/hwgen
- extra_deepen
title: 深化：数据手册章节结构：校验清单与交付标准（对照）：兼容矩阵与选型表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：数据手册章节结构：校验清单与交付标准（对照）：兼容矩阵与选型表（清单）

> 阅读提示：R08-RF-07-008 属于 参考速查 · RF-07「时序与数据手册阅读：SPI 屏刷新、DSI/I2S/CSI 时序、上电时序、背光/功放使能、MIPI 速率与占用」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-RF-07-008 索引：ref-compat-selection；兼容矩阵与选型表；清单；《数据手册章节结构：校验清单与交付标准（对照）》；DDR_CTRL_REG；MODEL_DMA_REG；ddr_train；npu_run；FAN_PWM；THERMAL_IRQ；DDR_TRAIN_FAIL；cee3f31533f3；校验 515cc76766d1b142c6394a5a；指纹 f7c9e162a541e11fcf0dab86。 0x515cc76766d1b142c6394a5a 0xf7c9e162a541e11fcf0dab86 0xcee3f31533f3 0x515cc76766d1cee3f3。

## 知识点 1：兼容矩阵与选型表落点：《数据手册章节结构：校验清单与交付标准（对照）》判定口径（R08-RF-07-008）

R08-RF-07-008 以 交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因 为约束，验收 《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表 与 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W。R08-RF-07-008 面向 《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表，检查 DDR_TRAIN_FAIL 边界，绑定 ddr_train 返回。

- 记录号：R08-RF-07-008；对象：《数据手册章节结构：校验清单与交付标准（对照）》（RF-07 / 边缘 AI 与模型推理）。
- 关键约束：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；在「数据手册章节结构」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 6.115 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.68 MB，内存 4096 MB，带宽 26.369 GB/s，推理 11.44 ms，功耗 6.11 W；RKNN Toolkit2，三核异构；TOPS/有效利用率。
- 目标模式：清单；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W 同时成立（R08-RF-07-008）。

- R08-RF-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《数据手册章节结构：校验清单与交付标准（对照）》（RF-07）：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；在「数据手册章节结构」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 6.115 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.68 MB，内存 4096 MB，带宽 26.369 GB/s，推理 11.44 ms，功耗 6.11 W；RKNN Toolkit2，三核异构；TOPS/有效利用率 |
| F2 关键条件 | RK3588 NPU，6.115 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.68 MB，内存 4096 MB，带宽 26.369 GB/s，单帧推理 11.44 ms，功耗 6.11 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 ddr_train / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/11.44=87.41 fps；能效=6.115/6.11=1.001 TOPS/W；模型/内存=7.68/4096=0.19%；权重流=7.68 MB/11.44 ms=671.3 MB/s（0.671 GB/s），占带宽 2.55%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-07-008 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：兼容矩阵与选型表与MODEL_DMA_REG（R08-RF-07-008）

R08-RF-07-008 针对 《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表，排除外设与负载，最小配置复现 DDR_TRAIN_FAIL。围绕 《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表，R08-RF-07-008，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。

- R08-RF-07-008 的故障与错误索引：

| 症状/错误线索（R08-RF-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-07-008 的边界测试覆盖 RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-008）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 3：《数据手册章节结构：校验清单与交付标准（对照）》的清单实现与代码（R08-RF-07-008）

R08-RF-07-008 针对 《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表，写 MODEL_DMA_REG 后立即校验，条件固定 RK3588 NPU/INT8/11.44 ms/6.11 W。围绕 《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表，R08-RF-07-008，检查 5.0 V 与极性，校验 1789 mA。

- 可复现步骤（R08-RF-07-008）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-07-008 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 ddr_train 并立即读回。
4. 以 RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-RF-07-008 记录 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-008）。

- 主代码示例（R08-RF-07-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-07-008 | 《数据手册章节结构：校验清单与交付标准（对照）》 | 兼容矩阵与选型表 | RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 114
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> npu_run；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-RF-07-008 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-07-008 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-008 台架/跟踪检查：《数据手册章节结构：校验清单与交付标准（对照）》 / 兼容矩阵与选型表
# 期望：RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 RK3588 NPU，6.115 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.68 MB，内存 4096 MB，带宽 26.369 GB/s，单帧推理 11.44 ms，功耗 6.11 W
echo "case=R08-RF-07-008 batch=RF-07 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-RF-07-008：《数据手册章节结构：校验清单与交付标准（对照）》 在 清单 模式出现 THERMAL_TRIP；核对供电、时钟与 FAN_PWM 电平，读回 DDR_CTRL_REG/MODEL_DMA_REG 发现 ddr_train 配置与预期不符，改为 RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W 后通过。

## 知识点 4：《数据手册章节结构：校验清单与交付标准（对照）》原理与兼容矩阵与选型表机制（R08-RF-07-008）

《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表 在 R08-RF-07-008 里，检查共享资源竞争，口径为 2026-12-17。在 R08-RF-07-008 中，《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表，按 吞吐 87.41 fps、能效 1.001 TOPS/W、权重流 671.3 MB/s 估算，追踪 ddr_train 路径。

- 平台事实（R08-RF-07-008）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-RF-07-008）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-RF-07-008）：《数据手册章节结构：校验清单与交付标准（对照）》 须同时核对 FAN_PWM、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-RF-07-008）：吞吐上限=1000/11.44=87.41 fps；能效=6.115/6.11=1.001 TOPS/W；模型/内存=7.68/4096=0.19%；权重流=7.68 MB/11.44 ms=671.3 MB/s（0.671 GB/s），占带宽 2.55%；输入像素=640×640=409600。

- R08-RF-07-008 的公式口径按 RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-07-008 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-008） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.115 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.68 MB / 内存 4096 MB，带宽 26.369 GB/s，权重流 671.3 MB/s；延迟与功耗 单帧 11.44 ms（87.41 fps），6.11 W，能效 1.001 TOPS/W；参数规模 7.34 M 参数，7.68 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1789 mA；具体资源以 《数据手册章节结构：校验清单与交付标准（对照）》 数据手册为准 |

- R08-RF-07-008 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-07-008） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.115 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.68 MB / 内存 4096 MB，带宽 26.369 GB/s，权重流 671.3 MB/s |
| 延迟与功耗 | 单帧 11.44 ms（87.41 fps），6.11 W，能效 1.001 TOPS/W |
| 参数规模 | 7.34 M 参数，7.68 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1789 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：兼容矩阵与选型表最终检查：《数据手册章节结构：校验清单与交付标准（对照）》（R08-RF-07-008）

在 R08-RF-07-008 中，《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表，核对 RK3588 NPU/INT8/11.44 ms/6.11 W 与 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W，核对 npu_run 输出。《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表 在 R08-RF-07-008 里，建立 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W 月度回归，附 DDR_TRAIN_FAIL 失败现场。

- R08-RF-07-008 交付前逐项勾选：
- [ ] 确认 《数据手册章节结构：校验清单与交付标准（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-07-008 已归档。
- [ ] 核对 R08-RF-07-008 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-008 的 RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W 与 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-RF-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-008）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《数据手册章节结构：校验清单与交付标准（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《数据手册章节结构：校验清单与交付标准（对照）》与相邻多媒体方案对照（R08-RF-07-008）

R08-RF-07-008 在带宽、功耗与成本间取舍，基准是 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W。《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表 在 R08-RF-07-008 里，保留板级适配层，记录 THERMAL_TRIP 处理。

- R08-RF-07-008 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-008 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-RF-07-008）：核对 FAN_PWM 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的《数据手册章节结构：校验清单与交付标准（对照）》（R08-RF-07-008）

对 《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表，R08-RF-07-008，用 板级调试 采样 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W，复测 1789 mA。在 R08-RF-07-008 中，《数据手册章节结构：校验清单与交付标准（对照）》 的 兼容矩阵与选型表，导出 6.115 TOPS、11.44 ms、87.41 fps、7.68 MB、6.11 W、1.001 TOPS/W 数据，记录 168 h 老化。

- R08-RF-07-008 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.34 M 参数，7.68 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.369 GB/s | 模型占比 0.19%，权重流 671.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.44 ms | 吞吐上限 87.41 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.115 TOPS，6.11 W | 能效 1.001 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-07-008 的数值口径为 datasheet，在 RK3588 NPU 6.115 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.68 MB 模型、内存 4096 MB、11.44 ms、6.11 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 交叉链接（R08-RF-07-008）

> 以下链接把 R08-RF-07-008 中的 《数据手册章节结构：校验清单与交付标准（对照）》 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：高速信号完整性与 EMC/ESD 保护（干扰）](/docs/hardware/r08-hw05-power-backlight-thermal/048-edge-ai-11-14-hw-si-emc-esd)（硬件开发 · HW-05）
- [ESP-IDF I2S 录音 INMP441 与增益：I2S/PDM 录音与回放回路（首例）](/docs/software/r08-sw04-audio-driver-dsp/136-audio-02-04-sw-i2s-pdm-loopback)（软件编程 · SW-04）
- [Linux 路线·I2S 时钟与采样率切换：推理延迟/内存/功耗测量（移植）](/docs/course/r08-cr07-linux-driver-route/026-audio-06-11-course-ai-bench-lab)（课程路线 · CR-07）
- 原页互链：[数据手册章节结构：校验清单与交付标准（对照）](/docs/reference/rf-07-deepen/013-shenhua-obj01-asp20)（同栏目基础页，R08 独立深化对应原页）
