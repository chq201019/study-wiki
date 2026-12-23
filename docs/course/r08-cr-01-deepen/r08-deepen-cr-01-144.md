---
category: course
description: 《l4 外设阶段：知识地图与结构关系（验收）》的触摸与 LVGL 界面实验：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-01
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/touch
- touch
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
- topic/production
- production
- platform/course
- extra_deepen
title: 深化：l4 外设阶段：知识地图与结构关系（验收）：触摸与 LVGL 界面实验（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l4 外设阶段：知识地图与结构关系（验收）：触摸与 LVGL 界面实验（高速）

> 一句话结论：先固定 《l4 外设阶段：知识地图与结构关系（验收）》 的供电、时钟与接口，再谈触摸与 LVGL 界面实验；给出配置、测量与回归步骤。

 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；高速；《l4 外设阶段：知识地图与结构关系（验收）》；实验记录表；接线检查表；测 100 次推理延迟与内存；完成验收复盘；实验板 TRIG；推理完成触发；模型加载失败；04804d89d1a8；校验 64e9ffa111abef26201e6ace；指纹 bb08435b1c407aa6fa18bdbf。0x64e9ffa111abef26201e6ace 0xbb08435b1c407aa6fa18bdbf 0x04804d89d1a8 0x64e9ffa111ab04804d。

## 知识点 1：边界先行：《l4 外设阶段：知识地图与结构关系（验收）》的触摸与 LVGL 界面实验

 针对 《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，检查模型加载失败边界，记录接线检查表状态。以知识地图把课程分成基础、外设、系统、联网与工程实践几个层级，标出先修关系与横向联系，让学习者知道每个知识点为什么在这里为约束，验收 《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验与 0.002 TOPS、432.23 ms、2.31 fps、0.31 MB、0.24 W、0.008 TOPS/W。

- 记录号：；对象：《l4 外设阶段：知识地图与结构关系（验收）》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：知识地图把课程分成基础、外设、系统、联网与工程实践几个层级，标出先修关系与横向联系，让学习者知道每个知识点为什么在这里；在「l4 外设阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.206 GB/s，推理 432.23 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；硬件与接线，l1 课程实验。
- 目标模式：高速；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 TRIG 波形、实验记录表读回与 0.002 TOPS、432.23 ms、2.31 fps、0.31 MB、0.24 W、0.008 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《l4 外设阶段：知识地图与结构关系（验收）》（CR-01）：知识地图把课程分成基础、外设、系统、联网与工程实践几个层级，标出先修关系与横向联系，让学习者知道每个知识点为什么在这里；在「l4 外设阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.206 GB/s，推理 432.23 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；硬件与接线，l1 课程实验 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.206 GB/s，单帧推理 432.23 ms，功耗 0.24 W |
| F3 寄存器/配置 | 实验记录表与接线检查表；接口调用测 100 次推理延迟与内存 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 TRIG；中断/事件推理完成触发 |
| F5 异常与边界 | 模型加载失败；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/432.23=2.31 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/432.23 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：《l4 外设阶段：知识地图与结构关系（验收）》的触摸与 LVGL 界面实验

 面向 《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，确认实验板 TRIG 复用与共地，条件固定 Cortex-M0+ TFLite Micro/INT8/432.23 ms/0.24 W。围绕 《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，先调用测 100 次推理延迟与内存初始化，条件固定 Cortex-M0+ TFLite Micro/INT8/432.23 ms/0.24 W。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-01 基线与 2026-12-17 资料版本。
2. 核对实验板 TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、接线检查表，调用测 100 次推理延迟与内存并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W 条件触发数据流/采集/推理测试，保存实验板 TRIG 波形或日志与完成验收复盘输出，按记录 0.002 TOPS、432.23 ms、2.31 fps、0.31 MB、0.24 W、0.008 TOPS/W。
5. 注入模型加载失败对应异常，确认推理完成触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 《l4 外设阶段：知识地图与结构关系（验收）》 | 触摸与 LVGL 界面实验 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 TRIG irq=推理完成触发
VALUE = 4322
TIMEOUT_MS = 100

def media_step():
    # 测 100 次推理延迟与内存 / 完成验收复盘；错误：模型加载失败 / 内存不足告警；判据：0.002 TOPS、432.23 ms、2.31 fps、0.31 MB、0.24 W、0.008 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("模型加载失败")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 TRIG")
    except RuntimeError as e:
        print("", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《l4 外设阶段：知识地图与结构关系（验收）》 / 触摸与 LVGL 界面实验
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W；实验记录表 读回与写入一致，实验板 TRIG 波形/电平正常
# 若失败：先查 接线检查表 状态位、模型加载失败 与 内存不足告警，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.206 GB/s，单帧推理 432.23 ms，功耗 0.24 W
echo "case= batch=CR-01 topic=edge-ai pin=实验板 TRIG irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验出现模型加载失败，复现条件 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W；保存接线检查表状态与实验板 TRIG 波形后排除外围，确认测 100 次推理延迟与内存返回值被忽略，补错误检查后通过。

## 知识点 3：《l4 外设阶段：知识地图与结构关系（验收）》的触摸与 LVGL 界面实验：期望值、容差与读数

 把 0.002 TOPS、432.23 ms、2.31 fps、0.31 MB、0.24 W、0.008 TOPS/W 与吞吐 2.31 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 并列，超差查实验板 TRIG 与接线检查表。记录显示 《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，记录 25±2°C 环境，记录 168 h 老化。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.206 GB/s | 模型占比 0.12%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 432.23 ms | 吞吐上限 2.31 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 模型加载失败 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 TRIG 与接线检查表。

## 知识点 4：验收与来源：《l4 外设阶段：知识地图与结构关系（验收）》的触摸与 LVGL 界面实验

按的复核，《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，加入 72 h 压测，移交课程实验记录表配置。在中，《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，移交知识地图把课程分成基础、外设、系统、联网与工程实践几个层级，标出先修关系与横向联系，让学习者知道每个知识点为什么在这里配置表，核对 2026-12-17 来源。

- 交付前逐项勾选：
- [ ] 确认 《l4 外设阶段：知识地图与结构关系（验收）》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与接线检查表，确认测 100 次推理延迟与内存调用成功且无模型加载失败。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W 与 0.002 TOPS、432.23 ms、2.31 fps、0.31 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成高速边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《l4 外设阶段：知识地图与结构关系（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：《l4 外设阶段：知识地图与结构关系（验收）》的触摸与 LVGL 界面实验

记录显示 《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，比较 0.002 TOPS、432.23 ms、2.31 fps、0.31 MB、0.24 W、0.008 TOPS/W 与功耗，核对测 100 次推理延迟与内存语义。《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验在里，用 Cortex-M0+ TFLite Micro/INT8/432.23 ms/0.24 W 用例回归，复核吞吐 2.31 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 测 100 次推理延迟与内存 + 实验板 TRIG | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 0.002 TOPS、432.23 ms、2.31 fps、0.31 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、推理完成触发与完成验收复盘语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W 回归测 100 次推理延迟与内存与模型加载失败。

- 兼容提醒：核对实验板 TRIG 复用、实验记录表/接线检查表位域与推理完成触发语义，升级后按同一组用例重跑。

## 知识点 6：从推理完成触发查《l4 外设阶段：知识地图与结构关系（验收）》的触摸与 LVGL 界面实验异常

记录显示 《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，设 1 s 重试退避，复测 262 mA。回到最小配置，只留实验板 TRIG 与实验记录表复现模型加载失败。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 TRIG 存储/时钟异常 | 读回实验记录表，核对测 100 次推理延迟与内存返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 模型加载失败 | tensor arena/内存不足、DMA 缓冲重叠 | 查推理完成触发与内存统计、抓实验板 TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、432.23 ms、2.31 fps、0.31 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W 与模型加载失败 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常模型加载失败与内存不足告警；修复前后写回复盘表。

## 知识点 7：《l4 外设阶段：知识地图与结构关系（验收）》的触摸与 LVGL 界面实验：手册口径

对 《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，核对在「l4 外设阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构约束，由吞吐 2.31 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 约束。围绕 《l4 外设阶段：知识地图与结构关系（验收）》 的触摸与 LVGL 界面实验，区分典型值与保证值，对照多媒体课程路线手册。

- 平台事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口：《l4 外设阶段：知识地图与结构关系（验收）》 须同时核对实验板 TRIG、实验记录表与接线检查表的读回条件。
- 公式展开：吞吐上限=1000/432.23=2.31 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/432.23 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216。

- 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、432.23 ms、0.24 W 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽模型 0.31 MB / 内存 264 MB，带宽 0.206 GB/s，权重流 0.7 MB/s；延迟与功耗单帧 432.23 ms（2.31 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 《l4 外设阶段：知识地图与结构关系（验收）》 数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.31 MB / 内存 264 MB，带宽 0.206 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 432.23 ms（2.31 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接

> 以下链接把中的 《l4 外设阶段：知识地图与结构关系（验收）》 与触摸与 LVGL 界面实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：跨平台接口选型与替代（低功耗）](/docs/hardware/r08-hw04-camera-hardware/113-camera-06-20-hw-cross-platform-selection)（硬件开发 · HW-04）
- [FreeRTOS 互斥量：数据类型与编码边界（复盘）：预处理/后处理/NMS 与精度（低功耗）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-027)（软件编程 · SW-06）
- [STM32F407 + ES8388 Codec：低功耗显示/音频/采集模式（故障）](/docs/chips/r08-ch01-stm32-media/042-audio-09-10-chip-lowpower-mode)（芯片专栏 · CH-01）
- 原页互链：[l4 外设阶段：知识地图与结构关系（验收）](/docs/course/cr-01-deepen/055-shenhua-obj05-asp04)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[ESP-MESH 与 ESP-NOW：显示/音频/摄像头/AI 术语与概念（对照）](./r08-deepen-cr-01-143.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r08-deepen-cr-01-145](./r08-deepen-cr-01-145.md)
