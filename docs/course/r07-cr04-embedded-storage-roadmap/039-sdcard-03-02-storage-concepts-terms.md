---
category: course
description: 存储路线第 3 站 SD/eMMC的存储概念与术语表：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-04-039）。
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
title: 存储路线第 3 站 SD/eMMC：存储概念与术语表（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 3 站 SD/eMMC：存储概念与术语表（满盘）

> 结论（R07-CR-04-039）：存储路线第 3 站 SD/eMMC 的 存储概念与术语表 先把 接线检查表 复位值与 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-CR-04-039 索引：storage-concepts-terms；存储概念与术语表；满盘；存储路线第 3 站 SD/eMMC；接线检查表；验收评分表；填写验收复盘表；完成掉电测试 100 次；实验板 CS；实验 tick 中断；挂载失败告警；22e8ae4e30be；校验 2bbaa36630c4134d7289731b；指纹 c573b4dce013c55ffe834d71。 0x2bbaa36630c4134d7289731b 0xc573b4dce013c55ffe834d71 0x22e8ae4e30be 0x2bbaa36630c422e8ae。

## 知识点 1：存储路线第 3 站 SD/eMMC：满盘场景下的存储概念与术语表结论（R07-CR-04-039）

在 R07-CR-04-039 中，存储路线第 3 站 SD/eMMC 的 存储概念与术语表，以 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 作为验收边界，未满足边界时不得进入下一阶段。在 R07-CR-04-039 中，存储路线第 3 站 SD/eMMC 的 存储概念与术语表，以 5.0 V 供电与 验收评分表 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、20 MB/s、块 512 B。

- 记录号：R07-CR-04-039；对象：存储路线第 3 站 SD/eMMC（CR-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验。
- 目标模式：满盘；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、接线检查表 读回与 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-CR-04-039）。

- R07-CR-04-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 3 站 SD/eMMC（CR-04）：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 接线检查表 与 验收评分表；接口调用 填写验收复盘表 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 CS；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 32 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-04-039 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储概念与术语表最终检查：存储路线第 3 站 SD/eMMC（R07-CR-04-039）

按 R07-CR-04-039 的记录，存储路线第 3 站 SD/eMMC 的 存储概念与术语表，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。维护窗口内复核 存储路线第 3 站 SD/eMMC 的 存储概念与术语表，R07-CR-04-039 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-CR-04-039 交付前逐项勾选：
- [ ] 确认 存储路线第 3 站 SD/eMMC 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-04-039 已归档。
- [ ] 核对 R07-CR-04-039 的 实验板 CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 验收评分表，确认 填写验收复盘表 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-04-039 的 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-04-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-04-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-04-039）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储路线第 3 站 SD/eMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：存储路线第 3 站 SD/eMMC的存储概念与术语表（R07-CR-04-039）

存储路线第 3 站 SD/eMMC 的 存储概念与术语表 在 R07-CR-04-039 里，先执行 填写验收复盘表 完成最小初始化，将结果写入验收记录与归档。在 R07-CR-04-039 中，存储路线第 3 站 SD/eMMC 的 存储概念与术语表，调用 完成掉电测试 100 次 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CR-04-039）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-04-039 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 接线检查表、验收评分表，调用 填写验收复盘表 并立即读回。
4. 以 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 CS 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-04-039 记录 32 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 挂载失败告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-04-039）。

- 主代码示例（R07-CR-04-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-04-039 | 存储路线第 3 站 SD/eMMC | 存储概念与术语表 | 32 GB、4-bit、50 MHz、20 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 33554432
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=验收评分表 pin=实验板 CS irq=实验 tick 中断；填写验收复盘表 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 32 GB、4-bit、50 MHz、20 MB/s、块 512 B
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
    atomic_write("r07-R07-CR-04-039.json", b'{"cid":"R07-CR-04-039","pages":%d}' % pages)
    print("R07-CR-04-039", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-04-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-04-039 台架/跟踪检查：存储路线第 3 站 SD/eMMC / 存储概念与术语表
# 期望：32 GB、4-bit、50 MHz、20 MB/s、块 512 B；接线检查表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 验收评分表 状态位、挂载失败告警 与 验收未通过，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-04-039 batch=CR-04 topic=sdcard pin=实验板 CS irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 现场 R07-CR-04-039：存储路线第 3 站 SD/eMMC 的 满盘 版本首次运行报 挂载失败告警；检查发现 实验板 CS 复用与默认配置冲突、接线检查表 写入顺序错误，按 完成掉电测试 100 次→填写验收复盘表 修正并复测。

## 知识点 4：存储路线第 3 站 SD/eMMC故障树与存储概念与术语表错误码（R07-CR-04-039）

对 存储路线第 3 站 SD/eMMC 的 存储概念与术语表，R07-CR-04-039，按供电、引脚、寄存器、事件逐层排除，确认 实验 tick 中断 计数与事件数一致。按 R07-CR-04-039 的记录，存储路线第 3 站 SD/eMMC 的 存储概念与术语表，先量 5.0 V 供电、共地与 实验板 CS 电平，记录恢复时间与损失数据范围。

- R07-CR-04-039 的故障与错误索引：

| 症状/错误线索（R07-CR-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、接线检查表 未使能 | 读回 接线检查表 与 验收评分表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 CS 波形与 填写验收复盘表 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-04-039 的边界测试覆盖 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-04-039）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 5：存储路线第 3 站 SD/eMMC的存储概念与术语表：手册口径（R07-CR-04-039）

对 存储路线第 3 站 SD/eMMC 的 存储概念与术语表，R07-CR-04-039 把执行链拆成供电与时钟、接线检查表 配置、完成掉电测试 100 次 读写逻辑与 实验 tick 中断 通知四段。在 R07-CR-04-039 中，存储路线第 3 站 SD/eMMC 的 存储概念与术语表，把 SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CR-04-039）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-04-039）：存储路线第 3 站 SD/eMMC 须同时核对 实验板 CS、接线检查表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-04-039）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 32 GB。

- R07-CR-04-039 的公式口径按 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-04-039 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-04-039） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 存储路线第 3 站 SD/eMMC 数据手册为准 |

- R07-CR-04-039 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-04-039） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：存储路线第 3 站 SD/eMMC的存储概念与术语表实测与复核（R07-CR-04-039）

R07-CR-04-039 针对 存储路线第 3 站 SD/eMMC 的 存储概念与术语表，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。R07-CR-04-039 处理 存储路线第 3 站 SD/eMMC 的 存储概念与术语表 时，用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 采样 32 GB、4-bit、50 MHz、20 MB/s、块 512 B，误差超过 0.5% 时按故障树复测。

- R07-CR-04-039 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 挂载失败告警 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-04-039 的数值口径为 calculated，在 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 CS 与 验收评分表。

## 知识点 7：移植视角：存储概念与术语表的另一种实现（R07-CR-04-039）

R07-CR-04-039 针对 存储路线第 3 站 SD/eMMC 的 存储概念与术语表，评估 满盘 场景下的供电与掉电裕量，把差异写入迁移检查表。版本对照提醒（R07-CR-04-039）：存储路线第 3 站 SD/eMMC 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-CR-04-039 的跨平台与替代方案对照：

| 对照维度（R07-CR-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 32 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、实验 tick 中断 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-04-039 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 填写验收复盘表 与 挂载失败告警。

- 兼容提醒（R07-CR-04-039）：核对 实验板 CS 复用、接线检查表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CR-04-039）

> 以下链接把 R07-CR-04-039 中的 存储路线第 3 站 SD/eMMC 与 存储概念与术语表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：W25Q64JV 与 3.3 V SPI 接线：多介质共存与引脚复用冲突（验收）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-011)（硬件开发 · HW-02）
- [Rust OTA 状态机与 A/B 槽：存储安全：加密/回滚/防降级（坏块）](/docs/software/r07-sw02-rust-storage/093-ota-11-20-storage-security-rollback)（软件编程 · SW-02）
- [RP2350 QSPI/OSPI 与 4 MB Flash：分区表与双 Bank 启动](/docs/chips/r07-ch03-rp2040-rp2350-storage/032-spi-flash-07-06-partition-dualbank-map)（芯片专栏 · CH-03）
