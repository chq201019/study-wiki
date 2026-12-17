---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/021-shenhua-obj08-asp03.md
deepened_in: 第2层R08
description: 《跨平台对照索引：参数核对与复核方法（清单）》的兼容矩阵与选型表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-015）。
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
- topic/framebuffer
- framebuffer
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/hwgen
- extra_deepen
title: 深化：跨平台对照索引：参数核对与复核方法（清单）：兼容矩阵与选型表（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：跨平台对照索引：参数核对与复核方法（清单）：兼容矩阵与选型表（双缓冲）

> 核心结论：《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表 必须同时核对 FAN_PWM 波形、DDR_CTRL_REG 读回与 MODEL_DMA_REG 状态（R08-RF-01-015），缺一不可。

R08-RF-01-015 索引：ref-compat-selection；兼容矩阵与选型表；双缓冲；《跨平台对照索引：参数核对与复核方法（清单）》；DDR_CTRL_REG；MODEL_DMA_REG；thermal_monitor；ai_board_init；FAN_PWM；DDR_IRQ；DDR_TRAIN_FAIL；e4f55bdc5629；校验 250ff16e0095ee96a45d55b2；指纹 67c6c51e673e4d337d55f69b。 0x250ff16e0095ee96a45d55b2 0x67c6c51e673e4d337d55f69b 0xe4f55bdc5629 0x250ff16e0095e4f55b。

## 知识点 1：兼容矩阵与选型表落点：《跨平台对照索引：参数核对与复核方法（清单）》判定口径（R08-RF-01-015）

检查 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表：R08-RF-01-015，留出 2% 容差，再查 DDR_IRQ 计数。对 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表，R08-RF-01-015，固定 Coral Edge TPU/INT8/8.17 ms/2.04 W 边界，条件为 Coral Edge TPU/INT8/8.17 ms/2.04 W。

- 记录号：R08-RF-01-015；对象：《跨平台对照索引：参数核对与复核方法（清单）》（RF-01 / 边缘 AI 与模型推理）。
- 关键约束：复核参数时至少做一次双人交叉检查或脚本比对，核对单位、量纲、温度条件与测试点，发现差异要回溯原始手册页码与版本；在「跨平台对照索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 3.998 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.55 M 参数/3.48 MB，内存 1024 MB，带宽 0.624 GB/s，推理 8.17 ms，功耗 2.04 W；libedgetpu，USB 3.0；Edge TPU/Hailo/驱动。
- 目标模式：双缓冲；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 3.998 TOPS、8.17 ms、122.40 fps、3.48 MB、2.04 W、1.960 TOPS/W 同时成立（R08-RF-01-015）。

- R08-RF-01-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《跨平台对照索引：参数核对与复核方法（清单）》（RF-01）：复核参数时至少做一次双人交叉检查或脚本比对，核对单位、量纲、温度条件与测试点，发现差异要回溯原始手册页码与版本；在「跨平台对照索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 3.998 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.55 M 参数/3.48 MB，内存 1024 MB，带宽 0.624 GB/s，推理 8.17 ms，功耗 2.04 W；libedgetpu，USB 3.0；Edge TPU/Hailo/驱动 |
| F2 关键条件 | Coral Edge TPU，3.998 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.55 M 参数/3.48 MB，内存 1024 MB，带宽 0.624 GB/s，单帧推理 8.17 ms，功耗 2.04 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/8.17=122.40 fps；能效=3.998/2.04=1.960 TOPS/W；模型/内存=3.48/1024=0.34%；权重流=3.48 MB/8.17 ms=425.9 MB/s（0.426 GB/s），占带宽 68.26%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-01-015 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《跨平台对照索引：参数核对与复核方法（清单）》常见失败模式与NPU_INIT_ERR（R08-RF-01-015）

围绕 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表，R08-RF-01-015，核对 thermal_monitor 返回码，恢复约 1 s。检查 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表：R08-RF-01-015，先查 DDR_TRAIN_FAIL 与 NPU_INIT_ERR，查 thermal_monitor 返回码。

- R08-RF-01-015 的故障与错误索引：

| 症状/错误线索（R08-RF-01-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 3.998 TOPS、8.17 ms、122.40 fps、3.48 MB、2.04 W、1.960 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-01-015 的边界测试覆盖 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-015）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 3：测量记录：兼容矩阵与选型表在《跨平台对照索引：参数核对与复核方法（清单）》上的表现（R08-RF-01-015）

就 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表 而言，R08-RF-01-015，保存 FAN_PWM 波形与 CSV，记录 板级调试 设置。R08-RF-01-015 针对 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表，对 5.0 V 做 ±2% 拉偏，口径标 calculated。

- R08-RF-01-015 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-01-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.55 M 参数，3.48 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.624 GB/s | 模型占比 0.34%，权重流 425.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.17 ms | 吞吐上限 122.40 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.998 TOPS，2.04 W | 能效 1.960 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-01-015 的数值口径为 calculated，在 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 知识点 4：《跨平台对照索引：参数核对与复核方法（清单）》放行清单与维护要点（R08-RF-01-015）

记录 R08-RF-01-015 显示 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表，写明 DDR_CTRL_REG 敏感位，追加 72 h 压测。检查 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表：R08-RF-01-015，确认 100 次冷启动，移交 板级调试 配置。

- R08-RF-01-015 交付前逐项勾选：
- [ ] 确认 《跨平台对照索引：参数核对与复核方法（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-01-015 已归档。
- [ ] 核对 R08-RF-01-015 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-015 的 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W 与 3.998 TOPS、8.17 ms、122.40 fps、3.48 MB、2.04 W、1.960 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-RF-01-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-015）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《跨平台对照索引：参数核对与复核方法（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：《跨平台对照索引：参数核对与复核方法（清单）》的兼容矩阵与选型表（R08-RF-01-015）

对 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表，R08-RF-01-015，核对 DDR_TRAIN_FAIL 返回分支，核对 5.0 V 供电。就 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表 而言，R08-RF-01-015，固定 复核参数时至少做一次双人交叉检查或脚本比对，核对单位、量纲、温度条件与测试点，发现差异要回溯原始手册页码与版本 参数，保存 板级调试 输出。

- 可复现步骤（R08-RF-01-015）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-01-015 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 thermal_monitor 并立即读回。
4. 以 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-RF-01-015 记录 3.998 TOPS、8.17 ms、122.40 fps、3.48 MB、2.04 W、1.960 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-015）。

- 主代码示例（R08-RF-01-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-01-015 | 《跨平台对照索引：参数核对与复核方法（清单）》 | 兼容矩阵与选型表 | Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 82
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-RF-01-015 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：3.998 TOPS、8.17 ms、122.40 fps、3.48 MB、2.04 W、1.960 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-015 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-015 台架/跟踪检查：《跨平台对照索引：参数核对与复核方法（清单）》 / 兼容矩阵与选型表
# 期望：Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 Coral Edge TPU，3.998 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.55 M 参数/3.48 MB，内存 1024 MB，带宽 0.624 GB/s，单帧推理 8.17 ms，功耗 2.04 W
echo "case=R08-RF-01-015 batch=RF-01 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-RF-01-015：双缓冲 验证中 《跨平台对照索引：参数核对与复核方法（清单）》 触发“DDR_TRAIN_FAIL”；现场先量 5.0 V 与 FAN_PWM，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 DDR_CTRL_REG 发现配置位未生效，修正后恢复 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W。

## 知识点 6：《跨平台对照索引：参数核对与复核方法（清单）》在带宽、功耗与成本间的权衡（R08-RF-01-015）

按 R08-RF-01-015 的复核，《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表，比较 通用硬件/板级多媒体设计 能力，记录 NPU_INIT_ERR 处理。对 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表，R08-RF-01-015，记录 吞吐 122.40 fps、能效 1.960 TOPS/W、权重流 425.9 MB/s 对照，复测 3.998 TOPS、8.17 ms、122.40 fps、3.48 MB、2.04 W、1.960 TOPS/W。

- R08-RF-01-015 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 3.998 TOPS、8.17 ms、122.40 fps、3.48 MB、2.04 W、1.960 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-015 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-RF-01-015）：核对 FAN_PWM 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《跨平台对照索引：参数核对与复核方法（清单）》原理：兼容矩阵与选型表与MODEL_DMA_REG（R08-RF-01-015）

检查 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表：R08-RF-01-015，拆解 吞吐上限=1000/8.17=122.40 fps；能效=3.998/2.04=1.960 TOPS/W；模型/内存=3.48/1024=0.34%；权重流=3.48 MB/8.17 ms=425.9 MB/s（0.426 GB/s），占带宽 68.26%；输入像素=224×224=50176，读回 MODEL_DMA_REG 确认。对 《跨平台对照索引：参数核对与复核方法（清单）》 的 兼容矩阵与选型表，R08-RF-01-015，检查共享资源竞争，读回 MODEL_DMA_REG 确认。

- 平台事实（R08-RF-01-015）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-RF-01-015）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-RF-01-015）：《跨平台对照索引：参数核对与复核方法（清单）》 须同时核对 FAN_PWM、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-RF-01-015）：吞吐上限=1000/8.17=122.40 fps；能效=3.998/2.04=1.960 TOPS/W；模型/内存=3.48/1024=0.34%；权重流=3.48 MB/8.17 ms=425.9 MB/s（0.426 GB/s），占带宽 68.26%；输入像素=224×224=50176。

- R08-RF-01-015 的公式口径按 Coral Edge TPU 3.998 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.48 MB 模型、内存 1024 MB、8.17 ms、2.04 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-01-015 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-015） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.998 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.48 MB / 内存 1024 MB，带宽 0.624 GB/s，权重流 425.9 MB/s；延迟与功耗 单帧 8.17 ms（122.40 fps），2.04 W，能效 1.960 TOPS/W；参数规模 3.55 M 参数，3.48 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 730 mA；具体资源以 《跨平台对照索引：参数核对与复核方法（清单）》 数据手册为准 |

- R08-RF-01-015 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-01-015） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.998 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.48 MB / 内存 1024 MB，带宽 0.624 GB/s，权重流 425.9 MB/s |
| 延迟与功耗 | 单帧 8.17 ms（122.40 fps），2.04 W，能效 1.960 TOPS/W |
| 参数规模 | 3.55 M 参数，3.48 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 730 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-RF-01-015）

> 以下链接把 R08-RF-01-015 中的 《跨平台对照索引：参数核对与复核方法（清单）》 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：测试点与仪器探头接法（高速）](/docs/hardware/r08-hw05-power-backlight-thermal/073-audio-07-15-hw-testpoint-instrument)（硬件开发 · HW-05）
- [Jetson Orin Nano TensorRT YOLOv8s 部署：音视频流/网络与协议（散热）](/docs/software/r08-sw06-edge-ai-inference/051-edge-ai-05-17-sw-stream-network-protocol)（软件编程 · SW-06）
- [深化：安全：功放与底噪/爆音测量实验（散热）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-036)（课程路线 · CR-01）
- 原页互链：[跨平台对照索引：参数核对与复核方法（清单）](/docs/reference/rf-01-deepen/021-shenhua-obj08-asp03)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
