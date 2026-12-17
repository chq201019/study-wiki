---
category: course
description: 存储路线第 3 站 SD/eMMC的页/扇区/块边界实验：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-04-094）。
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
title: 存储路线第 3 站 SD/eMMC：页/扇区/块边界实验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 3 站 SD/eMMC：页/扇区/块边界实验（验收）

> 结论先行：R07-CR-04-094 面向 **存储路线第 3 站 SD/eMMC** 的 **页/扇区/块边界实验**，在 存储课程路线（实验与验收记录） 上以 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-CR-04-094 索引：page-sector-lab；页/扇区/块边界实验；验收；存储路线第 3 站 SD/eMMC；验收评分表；实验记录表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 SCK；CS 下降沿触发；验收未通过；ffa9c7ac9db2；校验 ee54c05dec90143c68c14ef4；指纹 435a26c4e5d964d66e840ee0。 0xee54c05dec90143c68c14ef4 0x435a26c4e5d964d66e840ee0 0xffa9c7ac9db2 0xee54c05dec90ffa9c7。

## 知识点 1：R07-CR-04-094：存储路线第 3 站 SD/eMMC与页/扇区/块边界实验的边界

对 存储路线第 3 站 SD/eMMC 做 页/扇区/块边界实验 时，R07-CR-04-094 要求记录对象型号、验收评分表 复位值、实验板 SCK 外围电路与 验收 条件。就 存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验 而言，R07-CR-04-094，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CR-04-094；对象：存储路线第 3 站 SD/eMMC（CR-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验。
- 目标模式：验收；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、验收评分表 读回与 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-CR-04-094）。

- R07-CR-04-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 3 站 SD/eMMC（CR-04）：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 验收评分表 与 实验记录表；接口调用 创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 8 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-04-094 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储路线第 3 站 SD/eMMC跨平台对照与选型（R07-CR-04-094）

按 R07-CR-04-094 的记录，存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验，把 验收评分表、实验记录表 位域做成兼容矩阵，避免只凭典型值做选型结论。在 R07-CR-04-094 中，存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验，用同一组 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。

- R07-CR-04-094 的跨平台与替代方案对照：

| 对照维度（R07-CR-04-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 8 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、CS 下降沿触发 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-04-094 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 创建第一个 Flash 读写实验 与 验收未通过。

- 兼容提醒（R07-CR-04-094）：核对 实验板 SCK 复用、验收评分表/实验记录表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 3：存储路线第 3 站 SD/eMMC的页/扇区/块边界实验：手册口径（R07-CR-04-094）

R07-CR-04-094 给出的 存储路线第 3 站 SD/eMMC 关键条件是 8 GB、4-bit、50 MHz、20 MB/s、块 512 B，公式口径见本页 F6 行与下方基线表。就 存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验 而言，R07-CR-04-094，从 验收评分表 与 实验记录表 的状态位入手，这样能解释 验收未通过 的出现条件。

- 平台事实（R07-CR-04-094）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-04-094）：存储路线第 3 站 SD/eMMC 须同时核对 实验板 SCK、验收评分表 与 实验记录表 的读回条件。
- 公式展开（R07-CR-04-094）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 8 GB。

- R07-CR-04-094 的公式口径按 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-04-094 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-04-094） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 存储路线第 3 站 SD/eMMC 数据手册为准 |

- R07-CR-04-094 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-04-094） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：存储路线第 3 站 SD/eMMC的页/扇区/块边界实验实测与复核（R07-CR-04-094）

R07-CR-04-094 针对 存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验，同时记录 实验板 SCK 波形与 验收评分表 读回，所有文件名包含记录号与日期。R07-CR-04-094 处理 存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-CR-04-094 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-04-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 验收未通过 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-04-094 的数值口径为 calculated，在 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 实验记录表。

## 知识点 5：排错路径：页/扇区/块边界实验与实验记录表（R07-CR-04-094）

在 R07-CR-04-094 的排错记录里，存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。对 存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验 看门狗复位，R07-CR-04-094 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-CR-04-094 的故障与错误索引：

| 症状/错误线索（R07-CR-04-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 实验记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 SCK 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-04-094 的边界测试覆盖 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-04-094）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 6：页/扇区/块边界实验最终检查：存储路线第 3 站 SD/eMMC（R07-CR-04-094）

R07-CR-04-094 针对 存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验，按清单逐项勾选并保存证据，缺一项证据不得放行。按 R07-CR-04-094 的记录，存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-CR-04-094 交付前逐项勾选：
- [ ] 确认 存储路线第 3 站 SD/eMMC 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-04-094 已归档。
- [ ] 核对 R07-CR-04-094 的 实验板 SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 实验记录表，确认 创建第一个 Flash 读写实验 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-04-094 的 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-04-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-04-094 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-04-094）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储路线第 3 站 SD/eMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从验收评分表到创建第一个 Flash 读写实验：存储路线第 3 站 SD/eMMC配置（R07-CR-04-094）

代码按 存储课程路线（实验与验收记录） 的 创建第一个 Flash 读写实验 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-CR-04-094）。对 存储路线第 3 站 SD/eMMC 的 页/扇区/块边界实验，R07-CR-04-094，按 验收 模式组织配置与校验步骤，失败时按 验收未通过 分支记录现场。

- 可复现步骤（R07-CR-04-094）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-04-094 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、实验记录表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 记录串口输出与波形 输出，按 R07-CR-04-094 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 验收未通过 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-04-094）。

- 主代码示例（R07-CR-04-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-04-094 | 存储路线第 3 站 SD/eMMC | 页/扇区/块边界实验 | 8 GB、4-bit、50 MHz、20 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 8388608
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=实验记录表 pin=实验板 SCK irq=CS 下降沿触发；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 8 GB、4-bit、50 MHz、20 MB/s、块 512 B
    if pages <= 0:
        raise OSError("验收未通过")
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
    atomic_write("r07-R07-CR-04-094.json", b'{"cid":"R07-CR-04-094","pages":%d}' % pages)
    print("R07-CR-04-094", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-04-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-04-094 台架/跟踪检查：存储路线第 3 站 SD/eMMC / 页/扇区/块边界实验
# 期望：8 GB、4-bit、50 MHz、20 MB/s、块 512 B；验收评分表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 实验记录表 状态位、验收未通过 与 接线错误，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-04-094 batch=CR-04 topic=sdcard pin=实验板 SCK irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试 R07-CR-04-094：存储路线第 3 站 SD/eMMC 在 验收 模式出现 接线错误；核对供电、时钟与 实验板 SCK 电平，读回 验收评分表/实验记录表 发现 创建第一个 Flash 读写实验 配置与预期不符，改为 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 后通过。

## 交叉链接（R07-CR-04-094）

> 以下链接把 R07-CR-04-094 中的 存储路线第 3 站 SD/eMMC 与 页/扇区/块边界实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 BSL 与 USB 升级：Flash 寿命/坏块与数据保留（回滚）](/docs/hardware/r07-hw06-ota-boot-hardware/119-ota-11-12-flash-endurance-badblock)（硬件开发 · HW-06）
- [02 `global` 与 `nonlocal`](/docs/software/python/functions-02)（软件编程 · SW-06）
- [STM32WB 无线双核存储：实测基线与验收（冷启动）](/docs/chips/r07-ch01-stm32-storage/046-ota-11-20-measured-storage-baseline)（芯片专栏 · CH-01）
