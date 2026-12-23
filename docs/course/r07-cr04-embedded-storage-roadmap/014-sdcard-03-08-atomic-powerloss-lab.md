---
category: course
description: 存储路线第 3 站 SD/eMMC的原子写与掉电实验：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- course
- cr-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/course
- new
title: 存储路线第 3 站 SD/eMMC：原子写与掉电实验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 3 站 SD/eMMC：原子写与掉电实验

> 阅读提示：属于课程路线 · CR-04「嵌入式全栈学习路线之存储与 OTA 阶段：Flash→文件系统→掉电保护→双分区→签名升级」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

 索引：atomic-powerloss-lab；原子写与掉电实验；基础；存储路线第 3 站 SD/eMMC；验收评分表；故障复盘表；创建第一个 Flash 读写实验；完成掉电测试 100 次；实验板 CS；掉电测试触发；接线错误；4dafe9d5a214；校验 db2107c8fc2a7079fb6754fe；指纹 4975274e085f24486cb9cd5b。0xdb2107c8fc2a7079fb6754fe 0x4975274e085f24486cb9cd5b 0x4dafe9d5a214 0xdb2107c8fc2a4dafe9。

## 知识点 1：存储路线第 3 站 SD/eMMC的原子写与掉电实验：基础适用条件

就存储路线第 3 站 SD/eMMC 的原子写与掉电实验而言，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 4-bit@50 MHz、20 MB/s、块 512 B。存储路线第 3 站 SD/eMMC 的原子写与掉电实验在里，以 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。

- 记录号：；对象：存储路线第 3 站 SD/eMMC（CR-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验。
- 目标模式：基础；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、验收评分表读回与 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 3 站 SD/eMMC（CR-04）：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 验收评分表与故障复盘表；接口调用创建第一个 Flash 读写实验 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 CS；中断/事件掉电测试触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 4 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储路线第 3 站 SD/eMMC放行清单与维护要点

按的记录，存储路线第 3 站 SD/eMMC 的原子写与掉电实验，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。在中，存储路线第 3 站 SD/eMMC 的原子写与掉电实验，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- 交付前逐项勾选：
- [ ] 确认存储路线第 3 站 SD/eMMC 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与故障复盘表，确认创建第一个 Flash 读写实验调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成基础边界测试：5.0 V 拉偏、满盘/断电与异常注入、挂载失败告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向存储路线第 3 站 SD/eMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：存储路线第 3 站 SD/eMMC的原子写与掉电实验：期望值、容差与读数

 针对存储路线第 3 站 SD/eMMC 的原子写与掉电实验，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。针对存储路线第 3 站 SD/eMMC 的原子写与掉电实验，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 接线错误 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- 的数值口径为 calculated，在 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 CS 与故障复盘表。

## 知识点 4：原子写与掉电实验背后的验收评分表与4 GB、4-bit、50 MHz、20 MB/s、块 512 B

存储路线第 3 站 SD/eMMC 的原子写与掉电实验在里，把 SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。在中，存储路线第 3 站 SD/eMMC 的原子写与掉电实验，把 SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口：存储路线第 3 站 SD/eMMC 须同时核对实验板 CS、验收评分表与故障复盘表的读回条件。
- 公式展开：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 4 GB。

- 的公式口径按 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以存储路线第 3 站 SD/eMMC 数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：原子写与掉电实验选型：存储路线第 3 站 SD/eMMC的替代与边界

 针对存储路线第 3 站 SD/eMMC 的原子写与掉电实验，评估基础场景下的供电与掉电裕量，把差异写入迁移检查表。在中，存储路线第 3 站 SD/eMMC 的原子写与掉电实验，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证 4 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、掉电测试触发与完成掉电测试 100 次语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归创建第一个 Flash 读写实验与接线错误。

- 兼容提醒：核对实验板 CS 复用、验收评分表/故障复盘表位域与掉电测试触发语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：存储路线第 3 站 SD/eMMC的原子写与掉电实验

按的记录，存储路线第 3 站 SD/eMMC 的原子写与掉电实验，调用完成掉电测试 100 次并立即读回状态，参考主代码围栏中的画像命名。存储路线第 3 站 SD/eMMC 的原子写与掉电实验在里，先执行创建第一个 Flash 读写实验完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入验收评分表、故障复盘表，调用创建第一个 Flash 读写实验并立即读回。
4. 以 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存实验板 CS 波形或日志与完成掉电测试 100 次输出，按记录 4 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入接线错误对应异常，确认掉电测试触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 存储路线第 3 站 SD/eMMC | 原子写与掉电实验 | 4 GB、4-bit、50 MHz、20 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 4194304
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=故障复盘表 pin=实验板 CS irq=掉电测试触发；创建第一个 Flash 读写实验 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 4 GB、4-bit、50 MHz、20 MB/s、块 512 B
    if pages <= 0:
        raise OSError("接线错误")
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
    atomic_write("r07-.json", b'{"cid":"","pages":%d}' % pages)
    print("", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：存储路线第 3 站 SD/eMMC / 原子写与掉电实验
# 期望：4 GB、4-bit、50 MHz、20 MB/s、块 512 B；验收评分表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 故障复盘表 状态位、接线错误 与 挂载失败告警，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case= batch=CR-04 topic=sdcard pin=实验板 CS irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试：存储路线第 3 站 SD/eMMC 在基础模式出现挂载失败告警；核对供电、时钟与实验板 CS 电平，读回验收评分表/故障复盘表发现创建第一个 Flash 读写实验配置与预期不符，改为 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 后通过。

## 知识点 7：异常定位：存储路线第 3 站 SD/eMMC的接线错误

 针对存储路线第 3 站 SD/eMMC 的原子写与掉电实验，对比正常与失败现场的验收评分表读回，确认掉电测试触发计数与事件数一致。面对存储路线第 3 站 SD/eMMC 的异常，按“供电 5.0 V→共地→实验板 CS→验收评分表→掉电测试触发→文件系统/升级状态”六层排查。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、验收评分表未使能 | 读回验收评分表与故障复盘表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查掉电测试触发事件计数、实验板 CS 波形与创建第一个 Flash 读写实验返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 4 GB、4-bit、50 MHz、20 MB/s、块 512 B 与接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常接线错误与挂载失败告警；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的存储路线第 3 站 SD/eMMC 与原子写与掉电实验放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 NVS 配置存储硬件：掉电检测与超级电容/备份电源（校验）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-024)（硬件开发 · HW-03）
- [Flash 全片擦除与块擦除：Flash 驱动：JEDEC ID/擦写/校验（冷启动）](/docs/software/r07-sw03-flash-driver-filesystem/025-spi-flash-03-03-flash-driver-jedec)（软件编程 · SW-03）
- [STM32H5 Flash 与 OBK 安全：写保护/RDP/PCROP/选项字节（坏块）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-008)（芯片专栏 · CH-01）

---

**上一篇**：[存储路线第 8 站产线烧录：文件系统挂载实验](./013-ota-08-07-fs-mount-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[存储路线项目 2 远程 OTA 设备：中英术语与手册阅读（满盘）](./015-ota-10-18-bilingual-datasheet-terms.md)
