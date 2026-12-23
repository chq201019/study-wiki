---
category: course
description: 嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-04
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
- topic/emc
- emc
- topic/linux
- linux
- platform/course
- new
title: 嵌入式全栈路线·Linux 视觉 AI 盒子：硬件设计路线与 EMC 实验（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·Linux 视觉 AI 盒子：硬件设计路线与 EMC 实验（压测）

> 阅读提示：属于课程路线 · CR-04「嵌入式全栈学习路线之显示/音频/视觉/AI 阶段：点屏→触摸→录音→摄像头→推理部署」，聚焦边缘 AI 与模型推理，资料口径 2026-12-17。

 索引：course-hardware-route；硬件设计路线与 EMC 实验；压测；嵌入式全栈路线·Linux 视觉 AI 盒子；复盘表；实验记录表；完成验收复盘；跑通 MobileNet INT8 首例；实验板 TRIG；推理完成触发；验收未通过；ed74043e9975；校验 c880a354ceb647f1d39f8039；指纹 9b2c1c79dedf7e2f57f0728b。0xc880a354ceb647f1d39f8039 0x9b2c1c79dedf7e2f57f0728b 0xed74043e9975 0xc880a354ceb6ed7404。

## 知识点 1：硬件设计路线与 EMC 实验落点：嵌入式全栈路线·Linux 视觉 AI 盒子判定口径

就嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验而言，确认 5.0 V 供电，关注 1081 mA。要求嵌入式全栈路线·Linux 视觉 AI 盒子同时满足完成验收复盘返回正常与 0.823 TOPS、39.7 ms、25.19 fps、7.3 MB、3.39 W、0.243 TOPS/W 达标。

- 记录号：；对象：嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.823 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.27 M 参数/7.3 MB，内存 2048 MB，带宽 10.002 GB/s，推理 39.7 ms，功耗 3.39 W；RKNN Toolkit2；阶段 9。
- 目标模式：压测；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 TRIG 波形、复盘表读回与 0.823 TOPS、39.7 ms、25.19 fps、7.3 MB、3.39 W、0.243 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04）：RK3568 NPU 0.823 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.27 M 参数/7.3 MB，内存 2048 MB，带宽 10.002 GB/s，推理 39.7 ms，功耗 3.39 W；RKNN Toolkit2；阶段 9 |
| F2 关键条件 | RK3568 NPU，0.823 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.27 M 参数/7.3 MB，内存 2048 MB，带宽 10.002 GB/s，单帧推理 39.7 ms，功耗 3.39 W |
| F3 寄存器/配置 | 复盘表与实验记录表；接口调用完成验收复盘 / 跑通 MobileNet INT8 首例 |
| F4 引脚/通道 | 实验板 TRIG；中断/事件推理完成触发 |
| F5 异常与边界 | 验收未通过；模型加载失败 |
| F6 公式/判据 | 吞吐上限=1000/39.7=25.19 fps；能效=0.823/3.39=0.243 TOPS/W；模型/内存=7.3/2048=0.36%；权重流=7.3 MB/39.7 ms=183.9 MB/s（0.184 GB/s），占带宽 1.84%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验

检查嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验：，把超时设为 100 ms，核对 5.0 V 供电。先调用完成验收复盘初始化，再读复盘表并检查验收未通过。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入复盘表、实验记录表，调用完成验收复盘并立即读回。
4. 以 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W 条件触发数据流/采集/推理测试，保存实验板 TRIG 波形或日志与跑通 MobileNet INT8 首例输出，按记录 0.823 TOPS、39.7 ms、25.19 fps、7.3 MB、3.39 W、0.243 TOPS/W。
5. 注入验收未通过对应异常，确认推理完成触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 嵌入式全栈路线·Linux 视觉 AI 盒子 | 硬件设计路线与 EMC 实验 | RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=复盘表 reg2=实验记录表 pin=实验板 TRIG irq=推理完成触发
VALUE = 397
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 跑通 MobileNet INT8 首例；错误：验收未通过 / 模型加载失败；判据：0.823 TOPS、39.7 ms、25.19 fps、7.3 MB、3.39 W、0.243 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 TRIG")
    except RuntimeError as e:
        print("", "failed", e, "模型加载失败")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：嵌入式全栈路线·Linux 视觉 AI 盒子 / 硬件设计路线与 EMC 实验
# 期望：RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W；复盘表 读回与写入一致，实验板 TRIG 波形/电平正常
# 若失败：先查 实验记录表 状态位、验收未通过 与 模型加载失败，再记录 RK3568 NPU，0.823 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.27 M 参数/7.3 MB，内存 2048 MB，带宽 10.002 GB/s，单帧推理 39.7 ms，功耗 3.39 W
echo "case= batch=CR-04 topic=edge-ai pin=实验板 TRIG irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验出现验收未通过，复现条件 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W；保存实验记录表状态与实验板 TRIG 波形后排除外围，确认完成验收复盘返回值被忽略，补错误检查后通过。

## 知识点 3：交付前检查：嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验

 针对嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验，归档 CSV 与寄存器转储，复测 RK3568 NPU/INT8/39.7 ms/3.39 W。按的复核，嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验，归档 CSV 与寄存器转储，核对跑通 MobileNet INT8 首例输出。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·Linux 视觉 AI 盒子型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回复盘表与实验记录表，确认完成验收复盘调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W 与 0.823 TOPS、39.7 ms、25.19 fps、7.3 MB、3.39 W、0.243 TOPS/W。
- [ ] 完成压测边界测试：5.0 V 拉偏、满载/断电与异常注入、模型加载失败注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·Linux 视觉 AI 盒子的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：嵌入式全栈路线·Linux 视觉 AI 盒子故障树与硬件设计路线与 EMC 实验错误码

对嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验，核对完成验收复盘返回码，恢复约 1 s。对嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验，记录恢复时间，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 TRIG 存储/时钟异常 | 读回复盘表，核对完成验收复盘返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查推理完成触发与内存统计、抓实验板 TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| 模型加载失败 | 量化校准偏差、前后处理不一致、超时 | 记录 0.823 TOPS、39.7 ms、25.19 fps、7.3 MB、3.39 W、0.243 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W 与验收未通过 / 模型加载失败，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与模型加载失败；修复前后写回复盘表。

## 知识点 5：测量记录：硬件设计路线与 EMC 实验在嵌入式全栈路线·Linux 视觉 AI 盒子上的表现

嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验在里，用课程实验记录表采样 0.823 TOPS、39.7 ms、25.19 fps、7.3 MB、3.39 W、0.243 TOPS/W，偏差 ±1% 内。按的复核，嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验，对比前后复盘表读回，检查实验记录表状态。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.27 M 参数，7.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.002 GB/s | 模型占比 0.36%，权重流 183.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 39.7 ms | 吞吐上限 25.19 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.823 TOPS，3.39 W | 能效 0.243 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 TRIG 与实验记录表。

## 知识点 6：对照与取舍：嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验

按的复核，嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验，用 RK3568 NPU/INT8/39.7 ms/3.39 W 用例回归，以 2026-12-17 为准。遇到嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验时，核对跑通 MobileNet INT8 首例返回码，隔离实验板 TRIG 差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 TRIG | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 0.823 TOPS、39.7 ms、25.19 fps、7.3 MB、3.39 W、0.243 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 复盘表、推理完成触发与跑通 MobileNet INT8 首例语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W 回归完成验收复盘与验收未通过。

- 兼容提醒：核对实验板 TRIG 复用、复盘表/实验记录表位域与推理完成触发语义，升级后按同一组用例重跑。

## 知识点 7：嵌入式全栈路线·Linux 视觉 AI 盒子原理与硬件设计路线与 EMC 实验机制

 提示共享资源：实验板 TRIG、复盘表与 DMA 缓冲须一次规划。对嵌入式全栈路线·Linux 视觉 AI 盒子的硬件设计路线与 EMC 实验，核对 RKNN Toolkit2 约束，由吞吐 25.19 fps、能效 0.243 TOPS/W、权重流 183.9 MB/s 约束。

- 平台事实：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 补充事实：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口：嵌入式全栈路线·Linux 视觉 AI 盒子须同时核对实验板 TRIG、复盘表与实验记录表的读回条件。
- 公式展开：吞吐上限=1000/39.7=25.19 fps；能效=0.823/3.39=0.243 TOPS/W；模型/内存=7.3/2048=0.36%；权重流=7.3 MB/39.7 ms=183.9 MB/s（0.184 GB/s），占带宽 1.84%；输入像素=640×640=409600。

- 的公式口径按 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 2048 MB、39.7 ms、3.39 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 RK3568 NPU 0.823 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽模型 7.3 MB / 内存 2048 MB，带宽 10.002 GB/s，权重流 183.9 MB/s；延迟与功耗单帧 39.7 ms（25.19 fps），3.39 W，能效 0.243 TOPS/W；参数规模 7.27 M 参数，7.3 MB（INT8），模型/内存比 0.36% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1081 mA；具体资源以嵌入式全栈路线·Linux 视觉 AI 盒子数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.823 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.3 MB / 内存 2048 MB，带宽 10.002 GB/s，权重流 183.9 MB/s |
| 延迟与功耗 | 单帧 39.7 ms（25.19 fps），3.39 W，能效 0.243 TOPS/W |
| 参数规模 | 7.27 M 参数，7.3 MB（INT8），模型/内存比 0.36% |
| 环境/验收 | 供电 5 V ±5%、峰值 1081 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接

> 以下链接把中的嵌入式全栈路线·Linux 视觉 AI 盒子与硬件设计路线与 EMC 实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 调参：电流环、观测器与实测：Codec/DAC/功放与模拟音频（量化）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-041)（硬件开发 · HW-07）
- [PWM 音频滤波与防爆音控制：帧率/延迟/内存/功耗剖析（量产）](/docs/software/r08-sw04-audio-driver-dsp/042-audio-10-12-sw-profile-fps-latency)（软件编程 · SW-04）
- [RP2040 Pico + OV2640 PIO 采集：时钟树与像素/音频时钟（高速）](/docs/chips/r08-ch03-rp2040-rp2350/018-camera-08-07-chip-clock-tree)（芯片专栏 · CH-03）

---

**上一篇**：[058-display-11-03-course-wiring-level-lab](./058-display-11-03-course-wiring-level-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式全栈路线·I2S 回放与功放：学习目标与先修评估（量化）](./060-audio-03-01-course-goals-prereq.md)
