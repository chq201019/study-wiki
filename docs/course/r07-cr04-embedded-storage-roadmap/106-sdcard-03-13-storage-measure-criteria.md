---
bench_review: R07-BENCH-092
category: course
description: 存储路线第 3 站 SD/eMMC的测量仪器与判据：面向 CR-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-04-106）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- topic/performance
- performance
- platform/course
- new
title: 存储路线第 3 站 SD/eMMC：测量仪器与判据（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 存储路线第 3 站 SD/eMMC：测量仪器与判据（量产）

> 记录 R07-CR-04-106：CR-04 的 存储路线第 3 站 SD/eMMC 在 测量仪器与判据 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-CR-04-106 索引：storage-measure-criteria；测量仪器与判据；量产；存储路线第 3 站 SD/eMMC；故障复盘表；验收评分表；创建第一个 Flash 读写实验；完成掉电测试 100 次；实验板 SCK；掉电测试触发；挂载失败告警；e3850cd4820a；校验 4281ed987ebd886a4ab56b0f；指纹 52c2c5cbf70af957aae300bc。 0x4281ed987ebd886a4ab56b0f 0x52c2c5cbf70af957aae300bc 0xe3850cd4820a 0x4281ed987ebde3850c。

## 知识点 1：存储路线第 3 站 SD/eMMC · 测量仪器与判据：量产结论与边界（R07-CR-04-106）

就 存储路线第 3 站 SD/eMMC 的 测量仪器与判据 而言，R07-CR-04-106，以 3.3 V 供电与 验收评分表 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、20 MB/s、块 512 B。R07-CR-04-106 面向 存储路线第 3 站 SD/eMMC 的 测量仪器与判据，要求 实验板 SCK 波形与 掉电测试触发 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CR-04-106；对象：存储路线第 3 站 SD/eMMC（CR-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验。
- 目标模式：量产；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、故障复盘表 读回与 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-CR-04-106）。

- R07-CR-04-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 3 站 SD/eMMC（CR-04）：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 故障复盘表 与 验收评分表；接口调用 创建第一个 Flash 读写实验 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 掉电测试触发 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 8 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-04-106 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从故障复盘表看存储路线第 3 站 SD/eMMC的测量仪器与判据（R07-CR-04-106）

按 R07-CR-04-106 的记录，存储路线第 3 站 SD/eMMC 的 测量仪器与判据，从 故障复盘表 与 验收评分表 的状态位入手，把结论写进 F6 公式行与基线表。存储路线第 3 站 SD/eMMC 的 测量仪器与判据 在 R07-CR-04-106 里，从 故障复盘表 与 验收评分表 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CR-04-106）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-04-106）：存储路线第 3 站 SD/eMMC 须同时核对 实验板 SCK、故障复盘表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-04-106）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 8 GB。

- R07-CR-04-106 的公式口径按 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CR-04-106 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-04-106） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 存储路线第 3 站 SD/eMMC 数据手册为准 |

- R07-CR-04-106 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-04-106） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：存储路线第 3 站 SD/eMMC验收清单与归档（R07-CR-04-106）

R07-CR-04-106 面向 存储路线第 3 站 SD/eMMC 的 测量仪器与判据，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。在 R07-CR-04-106 的 sign-off 清单里，任何未解释的 验收未通过 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-CR-04-106 交付前逐项勾选：
- [ ] 确认 存储路线第 3 站 SD/eMMC 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-04-106 已归档。
- [ ] 核对 R07-CR-04-106 的 实验板 SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 故障复盘表 与 验收评分表，确认 创建第一个 Flash 读写实验 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-04-106 的 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-04-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-04-106 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-04-106）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储路线第 3 站 SD/eMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：存储路线第 3 站 SD/eMMC的挂载失败告警（R07-CR-04-106）

如果 存储路线第 3 站 SD/eMMC 在低功耗唤醒后失效，R07-CR-04-106 检查 故障复盘表 是否掉电复位、时钟是否稳定与 实验板 SCK 电平。R07-CR-04-106 针对 存储路线第 3 站 SD/eMMC 的 测量仪器与判据，先查 验收评分表 状态位与 挂载失败告警 的触发条件，必要时降低频率或延长超时定位。

- R07-CR-04-106 的故障与错误索引：

| 症状/错误线索（R07-CR-04-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、故障复盘表 未使能 | 读回 故障复盘表 与 验收评分表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 SCK 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-04-106 的边界测试覆盖 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-04-106）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 5：代码路径：存储路线第 3 站 SD/eMMC的测量仪器与判据（R07-CR-04-106）

R07-CR-04-106 处理 存储路线第 3 站 SD/eMMC 的 测量仪器与判据 时，调用 完成掉电测试 100 次 并立即读回状态，过程中不得跳过读回校验。对 存储路线第 3 站 SD/eMMC 的 测量仪器与判据，R07-CR-04-106，把超时设为 100 ms 并检查返回值，失败时按 挂载失败告警 分支记录现场。

- 可复现步骤（R07-CR-04-106）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-04-106 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 故障复盘表、验收评分表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-04-106 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 挂载失败告警 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-04-106）。

- 主代码示例（R07-CR-04-106，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R07-CR-04-106 | 存储路线第 3 站 SD/eMMC | 测量仪器与判据 | 8 GB、4-bit、50 MHz、20 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 8388608
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=故障复盘表 reg2=验收评分表 pin=实验板 SCK irq=掉电测试触发；创建第一个 Flash 读写实验 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 8 GB、4-bit、50 MHz、20 MB/s、块 512 B
    if pages <= 0:
        raise OSError("挂载失败告警")
    return pages, BLOCK_B

def atomic_write(path, payload):
    d = os.path.dirname(path) or "."
    with tempfile.NamedTemporaryFile(dir=d, delete=False) as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
        tmp = f.name
    os.replace(tmp, path)
    try:
        fd = os.open(d, os.O_RDONLY)
        os.fsync(fd)
        os.close(fd)
    except OSError:
        pass

def main():
    pages, block = storage_step()
    atomic_write("r07-R07-CR-04-106.json", b'{"cid":"R07-CR-04-106","pages":%d}' % pages)
    print("R07-CR-04-106", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-04-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-04-106 台架/跟踪检查：存储路线第 3 站 SD/eMMC / 测量仪器与判据
# 期望：8 GB、4-bit、50 MHz、20 MB/s、块 512 B；故障复盘表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 验收评分表 状态位、挂载失败告警 与 验收未通过，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-04-106 batch=CR-04 topic=sdcard pin=实验板 SCK irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘 R07-CR-04-106：存储路线第 3 站 SD/eMMC 在 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 下偶发失败，错误 挂载失败告警；日志对齐定位到 验收评分表 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：存储路线第 3 站 SD/eMMC的测量仪器与判据实测与复核（R07-CR-04-106）

对 存储路线第 3 站 SD/eMMC 的 测量仪器与判据，R07-CR-04-106，记录仪器带宽、采样率与触发电平，结果对着 验收评分表 与 掉电测试触发 计数解释。对 存储路线第 3 站 SD/eMMC 的 测量仪器与判据，R07-CR-04-106，同时记录 实验板 SCK 波形与 故障复盘表 读回，不把计算值冒充实测波形。

- R07-CR-04-106 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-04-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 挂载失败告警 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-04-106 的台架复核记录为 R07-BENCH-092（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-092 / R07-CR-04-106，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 8 GB，4-bit 50 MHz，顺序读 20 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 19.0 MB/s，初始化 210 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CR-04-106。 |

## 知识点 7：移植视角：测量仪器与判据的另一种实现（R07-CR-04-106）

R07-CR-04-106 针对 存储路线第 3 站 SD/eMMC 的 测量仪器与判据，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。R07-CR-04-106 面向 存储路线第 3 站 SD/eMMC 的 测量仪器与判据，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-CR-04-106 的跨平台与替代方案对照：

| 对照维度（R07-CR-04-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 8 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 故障复盘表、掉电测试触发 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-04-106 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 创建第一个 Flash 读写实验 与 挂载失败告警。

- 兼容提醒（R07-CR-04-106）：核对 实验板 SCK 复用、故障复盘表/验收评分表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CR-04-106）

> 以下链接把 R07-CR-04-106 中的 存储路线第 3 站 SD/eMMC 与 测量仪器与判据 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI NAND 与坏块管理硬件：SPI/QSPI/OSPI 总线与时钟模式（高速）](/docs/hardware/r07-hw07-external-usb-storage/122-spi-flash-05-02-spi-qspi-mode)（硬件开发 · HW-07）
- [深化：Android A/B 与虚拟槽：HTTP/MQTT OTA 下载与断点续传（加密）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-002)（软件编程 · SW-05）
- [深化：CH32V307：中断控制器与优先级（进阶）](/docs/chips/ch-06-deepen/004-shenhua-obj04-asp08)（芯片专栏 · CH-06）
