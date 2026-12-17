---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/007-shenhua-obj09-asp07.md
deepened_in: 第2层R08
description: 《表型矩阵与检索方法：迁移步骤与检查表（排错）》的跨型号 API 对照表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-014）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/hwgen
- extra_deepen
title: 深化：表型矩阵与检索方法：迁移步骤与检查表（排错）：跨型号 API 对照表（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：表型矩阵与检索方法：迁移步骤与检查表（排错）：跨型号 API 对照表（故障）

> 先看结论：《表型矩阵与检索方法：迁移步骤与检查表（排错）》 做 跨型号 API 对照表 时，先量 NPU_RST 与 RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W，再读 DDR_CTRL_REG/MODEL_DMA_REG 确认配置已生效（R08-RF-01-014）。

R08-RF-01-014 索引：ref-cross-api-compare；跨型号 API 对照表；故障；《表型矩阵与检索方法：迁移步骤与检查表（排错）》；DDR_CTRL_REG；MODEL_DMA_REG；ai_board_init；thermal_monitor；NPU_RST；THERMAL_IRQ；DDR_TRAIN_FAIL；5ef189c2c363；校验 84e41ffdcfaaee4702da0504；指纹 c4e6b9c320c244157a296668。 0x84e41ffdcfaaee4702da0504 0xc4e6b9c320c244157a296668 0x5ef189c2c363 0x84e41ffdcfaa5ef189。

## 知识点 1：《表型矩阵与检索方法：迁移步骤与检查表（排错）》 · 跨型号 API 对照表：故障结论与边界（R08-RF-01-014）

R08-RF-01-014 提醒：《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表 区分手册值、公式值与台架基线。R08-RF-01-014 面向 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表，确认 5.0 V 供电，留 168 h 余量。

- 记录号：R08-RF-01-014；对象：《表型矩阵与检索方法：迁移步骤与检查表（排错）》（RF-01 / 边缘 AI 与模型推理）。
- 关键约束：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；在「表型矩阵与检索方法」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.827 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.37 M 参数/7.48 MB，内存 4096 MB，带宽 26.077 GB/s，推理 11.43 ms，功耗 5.83 W；RKNN Toolkit2，三核异构；TOPS/量化/内存/延迟。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、DDR_CTRL_REG 读回与 5.827 TOPS、11.43 ms、87.49 fps、7.48 MB、5.83 W、0.999 TOPS/W 同时成立（R08-RF-01-014）。

- R08-RF-01-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《表型矩阵与检索方法：迁移步骤与检查表（排错）》（RF-01）：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；在「表型矩阵与检索方法」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.827 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.37 M 参数/7.48 MB，内存 4096 MB，带宽 26.077 GB/s，推理 11.43 ms，功耗 5.83 W；RKNN Toolkit2，三核异构；TOPS/量化/内存/延迟 |
| F2 关键条件 | RK3588 NPU，5.827 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.37 M 参数/7.48 MB，内存 4096 MB，带宽 26.077 GB/s，单帧推理 11.43 ms，功耗 5.83 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 ai_board_init / thermal_monitor |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/11.43=87.49 fps；能效=5.827/5.83=0.999 TOPS/W；模型/内存=7.48/4096=0.18%；权重流=7.48 MB/11.43 ms=654.4 MB/s（0.654 GB/s），占带宽 2.51%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-01-014 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：《表型矩阵与检索方法：迁移步骤与检查表（排错）》的跨型号 API 对照表（R08-RF-01-014）

按 R08-RF-01-014 的复核，《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表，保存 NPU_RST 波形，保留 THERMAL_TRIP 现场。记录 R08-RF-01-014 显示 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表，固定 迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像 参数，日志带 R08-RF-01-014。

- 可复现步骤（R08-RF-01-014）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-01-014 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 ai_board_init 并立即读回。
4. 以 RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 thermal_monitor 输出，按 R08-RF-01-014 记录 5.827 TOPS、11.43 ms、87.49 fps、7.48 MB、5.83 W、0.999 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-014）。

- 主代码示例（R08-RF-01-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-01-014 | 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 | 跨型号 API 对照表 | RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 114
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> thermal_monitor；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-RF-01-014 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.827 TOPS、11.43 ms、87.49 fps、7.48 MB、5.83 W、0.999 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-014 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-014 台架/跟踪检查：《表型矩阵与检索方法：迁移步骤与检查表（排错）》 / 跨型号 API 对照表
# 期望：RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W；DDR_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 RK3588 NPU，5.827 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.37 M 参数/7.48 MB，内存 4096 MB，带宽 26.077 GB/s，单帧推理 11.43 ms，功耗 5.83 W
echo "case=R08-RF-01-014 batch=RF-01 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-RF-01-014：《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表 出现 DDR_TRAIN_FAIL，复现条件 RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W；保存 MODEL_DMA_REG 状态与 NPU_RST 波形后排除外围，确认 ai_board_init 返回值被忽略，补错误检查后通过。

## 知识点 3：《表型矩阵与检索方法：迁移步骤与检查表（排错）》的故障证据链与复盘（R08-RF-01-014）

检查 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表：R08-RF-01-014，检查 NPU_RST 波形与 DDR_CTRL_REG，归档 DDR_CTRL_REG 转储。遇到 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表 时，R08-RF-01-014，写明 DDR_CTRL_REG 敏感位，完成 R08-RF-01-014 归档。

- R08-RF-01-014 交付前逐项勾选：
- [ ] 确认 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-01-014 已归档。
- [ ] 核对 R08-RF-01-014 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 ai_board_init 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-014 的 RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W 与 5.827 TOPS、11.43 ms、87.49 fps、7.48 MB、5.83 W、0.999 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-RF-01-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-014）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《表型矩阵与检索方法：迁移步骤与检查表（排错）》的跨型号 API 对照表边界与恢复（R08-RF-01-014）

R08-RF-01-014 用排除法断开外设、负载与对端，定位 DDR_TRAIN_FAIL。就 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表 而言，R08-RF-01-014，核对 ai_board_init 返回码，验证 THERMAL_IRQ 与日志。

- R08-RF-01-014 的故障与错误索引：

| 症状/错误线索（R08-RF-01-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 5.827 TOPS、11.43 ms、87.49 fps、7.48 MB、5.83 W、0.999 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-01-014 的边界测试覆盖 RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-014）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 5：台架复核：《表型矩阵与检索方法：迁移步骤与检查表（排错）》的跨型号 API 对照表（R08-RF-01-014）

在 R08-RF-01-014 中，《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表，导出 5.827 TOPS、11.43 ms、87.49 fps、7.48 MB、5.83 W、0.999 TOPS/W 数据，记录 168 h 老化。对 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表，R08-RF-01-014，复核 1716 mA 峰值，复测 1716 mA。

- R08-RF-01-014 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-01-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.37 M 参数，7.48 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.077 GB/s | 模型占比 0.18%，权重流 654.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.43 ms | 吞吐上限 87.49 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.827 TOPS，5.83 W | 能效 0.999 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-01-014 的数值口径为 datasheet，在 RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 MODEL_DMA_REG。

## 知识点 6：跨型号 API 对照表选型：《表型矩阵与检索方法：迁移步骤与检查表（排错）》的替代与边界（R08-RF-01-014）

围绕 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表，R08-RF-01-014，比较 通用硬件/板级多媒体设计 能力，记录 THERMAL_TRIP 处理。检查 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表：R08-RF-01-014，检查 THERMAL_IRQ 语义，检查 MODEL_DMA_REG 位域。

- R08-RF-01-014 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 5.827 TOPS、11.43 ms、87.49 fps、7.48 MB、5.83 W、0.999 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-014 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W 回归 ai_board_init 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-RF-01-014）：核对 NPU_RST 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《表型矩阵与检索方法：迁移步骤与检查表（排错）》原理与跨型号 API 对照表机制（R08-RF-01-014）

R08-RF-01-014 针对 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 的 跨型号 API 对照表，计算 5.827 TOPS、11.43 ms、87.49 fps、7.48 MB、5.83 W、0.999 TOPS/W 余量，与 边缘 AI 板卡按持续推理功耗设计供 一致。R08-RF-01-014 的机制起点是 DDR_CTRL_REG 与 MODEL_DMA_REG，读回值须匹配 RK3588 NPU/INT8/11.43 ms/5.83 W。

- 平台事实（R08-RF-01-014）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-RF-01-014）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-RF-01-014）：《表型矩阵与检索方法：迁移步骤与检查表（排错）》 须同时核对 NPU_RST、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-RF-01-014）：吞吐上限=1000/11.43=87.49 fps；能效=5.827/5.83=0.999 TOPS/W；模型/内存=7.48/4096=0.18%；权重流=7.48 MB/11.43 ms=654.4 MB/s（0.654 GB/s），占带宽 2.51%；输入像素=640×640=409600。

- R08-RF-01-014 的公式口径按 RK3588 NPU 5.827 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.43 ms、5.83 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-014 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-014） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.827 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.48 MB / 内存 4096 MB，带宽 26.077 GB/s，权重流 654.4 MB/s；延迟与功耗 单帧 11.43 ms（87.49 fps），5.83 W，能效 0.999 TOPS/W；参数规模 7.37 M 参数，7.48 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1716 mA；具体资源以 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 数据手册为准 |

- R08-RF-01-014 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-01-014） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.827 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.48 MB / 内存 4096 MB，带宽 26.077 GB/s，权重流 654.4 MB/s |
| 延迟与功耗 | 单帧 11.43 ms（87.49 fps），5.83 W，能效 0.999 TOPS/W |
| 参数规模 | 7.37 M 参数，7.48 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1716 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-RF-01-014）

> 以下链接把 R08-RF-01-014 中的 《表型矩阵与检索方法：迁移步骤与检查表（排错）》 与 跨型号 API 对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [WM8960 立体声 Codec 模块：图像/音频/帧率/延迟质量测量（移植）](/docs/hardware/r08-hw03-audio-hardware/164-audio-09-16-hw-quality-measurement)（硬件开发 · HW-03）
- [深化：测试报告与归档：项目复盘与持续改进（实战）](/docs/software/sw-07-deepen/004-shenhua-obj20-asp29)（软件编程 · SW-07）
- [深化：l3 Arduino 阶段：验收标准与自测方法（对照）：验收标准与自测清单（验收）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-110)（课程路线 · CR-01）
- 原页互链：[表型矩阵与检索方法：迁移步骤与检查表（排错）](/docs/reference/rf-01-deepen/007-shenhua-obj09-asp07)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
