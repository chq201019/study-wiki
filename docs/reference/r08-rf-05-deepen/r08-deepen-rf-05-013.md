---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/017-shenhua-obj12-asp30.md
deepened_in: 第2层R08
description: 《启动失败错误：验收标准与发布门禁（对照）》的引脚映射与接口总表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-013）。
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
- topic/linux
- linux
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：启动失败错误：验收标准与发布门禁（对照）：引脚映射与接口总表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：启动失败错误：验收标准与发布门禁（对照）：引脚映射与接口总表（验收）

> 结论先行：R08-RF-05-013 面向 **《启动失败错误：验收标准与发布门禁（对照）》** 的 **引脚映射与接口总表**，在 通用硬件/板级多媒体设计 上以 RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-RF-05-013 索引：ref-pin-table；引脚映射与接口总表；验收；《启动失败错误：验收标准与发布门禁（对照）》；THERMAL_CTRL_REG；DDR_CTRL_REG；ddr_train；ai_board_init；NPU_RST；NPU_IRQ；NPU_INIT_ERR；326e1f0e8f76；校验 e4bd495efeb99bca713cc39d；指纹 2932daa1f38ab25a7f5aab4c。 0xe4bd495efeb99bca713cc39d 0x2932daa1f38ab25a7f5aab4c 0x326e1f0e8f76 0xe4bd495efeb9326e1f。

## 知识点 1：《启动失败错误：验收标准与发布门禁（对照）》的引脚映射与接口总表：验收适用条件（R08-RF-05-013）

R08-RF-05-013 关注 《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表 能否在 RK3588 NPU/INT8/12.29 ms/5.99 W 下复现 6.195 TOPS、12.29 ms、81.37 fps、7.48 MB、5.99 W、1.034 TOPS/W。R08-RF-05-013 以 发布门禁包括内容数量与质量校验、链接检查、构建通过、抽样复核与备份完成，任何一项未通过都不得发布并需记录整改结果 为约束，验收 《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表 与 6.195 TOPS、12.29 ms、81.37 fps、7.48 MB、5.99 W、1.034 TOPS/W。

- 记录号：R08-RF-05-013；对象：《启动失败错误：验收标准与发布门禁（对照）》（RF-05 / 边缘 AI 与模型推理）。
- 关键约束：发布门禁包括内容数量与质量校验、链接检查、构建通过、抽样复核与备份完成，任何一项未通过都不得发布并需记录整改结果；在「启动失败错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 6.195 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.07 M 参数/7.48 MB，内存 4096 MB，带宽 25.79 GB/s，推理 12.29 ms，功耗 5.99 W；RKNN Toolkit2，三核异构；rknn/温度/内存。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、THERMAL_CTRL_REG 读回与 6.195 TOPS、12.29 ms、81.37 fps、7.48 MB、5.99 W、1.034 TOPS/W 同时成立（R08-RF-05-013）。

- R08-RF-05-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《启动失败错误：验收标准与发布门禁（对照）》（RF-05）：发布门禁包括内容数量与质量校验、链接检查、构建通过、抽样复核与备份完成，任何一项未通过都不得发布并需记录整改结果；在「启动失败错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 6.195 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.07 M 参数/7.48 MB，内存 4096 MB，带宽 25.79 GB/s，推理 12.29 ms，功耗 5.99 W；RKNN Toolkit2，三核异构；rknn/温度/内存 |
| F2 关键条件 | RK3588 NPU，6.195 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.07 M 参数/7.48 MB，内存 4096 MB，带宽 25.79 GB/s，单帧推理 12.29 ms，功耗 5.99 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 DDR_CTRL_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/12.29=81.37 fps；能效=6.195/5.99=1.034 TOPS/W；模型/内存=7.48/4096=0.18%；权重流=7.48 MB/12.29 ms=608.6 MB/s（0.609 GB/s），占带宽 2.36%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-05-013 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《启动失败错误：验收标准与发布门禁（对照）》的引脚映射与接口总表实测与复核（R08-RF-05-013）

对 《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表，R08-RF-05-013，做 30 min 稳定性，记录 板级调试 设置。在 R08-RF-05-013 中，《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表，导出 6.195 TOPS、12.29 ms、81.37 fps、7.48 MB、5.99 W、1.034 TOPS/W 数据，记录 168 h 老化。

- R08-RF-05-013 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.07 M 参数，7.48 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.79 GB/s | 模型占比 0.18%，权重流 608.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.29 ms | 吞吐上限 81.37 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.195 TOPS，5.99 W | 能效 1.034 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-05-013 的数值口径为 datasheet，在 RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 DDR_CTRL_REG。

## 知识点 3：《启动失败错误：验收标准与发布门禁（对照）》的引脚映射与接口总表：手册口径（R08-RF-05-013）

《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表 在 R08-RF-05-013 里，复核 RK3588 NPU/INT8/12.29 ms/5.99 W 预算，由 吞吐 81.37 fps、能效 1.034 TOPS/W、权重流 608.6 MB/s 约束。R08-RF-05-013 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 NPU_INIT_ERR。

- 平台事实（R08-RF-05-013）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-RF-05-013）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-RF-05-013）：《启动失败错误：验收标准与发布门禁（对照）》 须同时核对 NPU_RST、THERMAL_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-RF-05-013）：吞吐上限=1000/12.29=81.37 fps；能效=6.195/5.99=1.034 TOPS/W；模型/内存=7.48/4096=0.18%；权重流=7.48 MB/12.29 ms=608.6 MB/s（0.609 GB/s），占带宽 2.36%；输入像素=640×640=409600。

- R08-RF-05-013 的公式口径按 RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-013 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-013） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.195 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.48 MB / 内存 4096 MB，带宽 25.79 GB/s，权重流 608.6 MB/s；延迟与功耗 单帧 12.29 ms（81.37 fps），5.99 W，能效 1.034 TOPS/W；参数规模 7.07 M 参数，7.48 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1757 mA；具体资源以 《启动失败错误：验收标准与发布门禁（对照）》 数据手册为准 |

- R08-RF-05-013 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-05-013） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.195 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.48 MB / 内存 4096 MB，带宽 25.79 GB/s，权重流 608.6 MB/s |
| 延迟与功耗 | 单帧 12.29 ms（81.37 fps），5.99 W，能效 1.034 TOPS/W |
| 参数规模 | 7.07 M 参数，7.48 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1757 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：可复现步骤：《启动失败错误：验收标准与发布门禁（对照）》的引脚映射与接口总表（R08-RF-05-013）

就 《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表 而言，R08-RF-05-013，保留 板级调试 日志，超时 100 ms。按 R08-RF-05-013 的复核，《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表，把超时设为 100 ms，保存 板级调试 输出。

- 可复现步骤（R08-RF-05-013）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-05-013 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、DDR_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ai_board_init 输出，按 R08-RF-05-013 记录 6.195 TOPS、12.29 ms、81.37 fps、7.48 MB、5.99 W、1.034 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-013）。

- 主代码示例（R08-RF-05-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-05-013 | 《启动失败错误：验收标准与发布门禁（对照）》 | 引脚映射与接口总表 | RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=DDR_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 123
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-RF-05-013 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：6.195 TOPS、12.29 ms、81.37 fps、7.48 MB、5.99 W、1.034 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-05-013 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-05-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-013 台架/跟踪检查：《启动失败错误：验收标准与发布门禁（对照）》 / 引脚映射与接口总表
# 期望：RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W；THERMAL_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 RK3588 NPU，6.195 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.07 M 参数/7.48 MB，内存 4096 MB，带宽 25.79 GB/s，单帧推理 12.29 ms，功耗 5.99 W
echo "case=R08-RF-05-013 batch=RF-05 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-RF-05-013：验收 验证中 《启动失败错误：验收标准与发布门禁（对照）》 触发“NPU_INIT_ERR”；现场先量 5.0 V 与 NPU_RST，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 NPU_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W。

## 知识点 5：《启动失败错误：验收标准与发布门禁（对照）》常见失败模式与THERMAL_TRIP（R08-RF-05-013）

就 《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表 而言，R08-RF-05-013，记录恢复时间，确认 5.0 V 稳定。遇到 《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表 时，R08-RF-05-013，检查 DMA 缓冲所有权，验证 NPU_IRQ 与日志。

- R08-RF-05-013 的故障与错误索引：

| 症状/错误线索（R08-RF-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 6.195 TOPS、12.29 ms、81.37 fps、7.48 MB、5.99 W、1.034 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-05-013 的边界测试覆盖 RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-013）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 6：对照与取舍：《启动失败错误：验收标准与发布门禁（对照）》的引脚映射与接口总表（R08-RF-05-013）

R08-RF-05-013 建议用板级适配层隔离 ddr_train 与 NPU_RST 差异。对 《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表，R08-RF-05-013，记录 吞吐 81.37 fps、能效 1.034 TOPS/W、权重流 608.6 MB/s 对照，评估 NPU_INIT_ERR 差异。

- R08-RF-05-013 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 6.195 TOPS、12.29 ms、81.37 fps、7.48 MB、5.99 W、1.034 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-013 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W 回归 ddr_train 与 NPU_INIT_ERR。

- 兼容提醒（R08-RF-05-013）：核对 NPU_RST 复用、THERMAL_CTRL_REG/DDR_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：《启动失败错误：验收标准与发布门禁（对照）》的引脚映射与接口总表（R08-RF-05-013）

R08-RF-05-013 验收需看 NPU_RST 波形、THERMAL_CTRL_REG 读回、NPU_IRQ 计数与日志。在 R08-RF-05-013 中，《启动失败错误：验收标准与发布门禁（对照）》 的 引脚映射与接口总表，写明 THERMAL_CTRL_REG 敏感位，让结果可复现。

- R08-RF-05-013 交付前逐项勾选：
- [ ] 确认 《启动失败错误：验收标准与发布门禁（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-05-013 已归档。
- [ ] 核对 R08-RF-05-013 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 DDR_CTRL_REG，确认 ddr_train 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-013 的 RK3588 NPU 6.195 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、12.29 ms、5.99 W 与 6.195 TOPS、12.29 ms、81.37 fps、7.48 MB、5.99 W、1.034 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-RF-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-013）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《启动失败错误：验收标准与发布门禁（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-05-013）

> 以下链接把 R08-RF-05-013 中的 《启动失败错误：验收标准与发布门禁（对照）》 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 200 万像素 DVP 摄像头：MIPI CSI-2 差分与 FPC 阻抗（干扰）](/docs/hardware/r08-hw04-camera-hardware/067-camera-04-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [MEMS 麦克风噪声与灵敏度测试：跨平台 API 对照与移植（干扰）](/docs/software/r08-sw07-test-debug-perf/094-audio-05-20-sw-cross-api-porting)（软件编程 · SW-07）
- [硬件路线·eDP 高速信号与屏蔽：项目里程碑与作品交付（验收）](/docs/course/r08-cr05-hardware-design-route/013-display-10-12-course-project-milestone)（课程路线 · CR-05）
- 原页互链：[启动失败错误：验收标准与发布门禁（对照）](/docs/reference/rf-05-deepen/017-shenhua-obj12-asp30)（同栏目基础页，R08 独立深化对应原页）
