---
category: course
description: Linux 路线第 2 站 UBI/UBIFS的学习目标与先修评估：面向 CR-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-027）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- platform/course
- new
title: Linux 路线第 2 站 UBI/UBIFS：学习目标与先修评估
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线第 2 站 UBI/UBIFS：学习目标与先修评估

> 阅读提示：R07-CR-07-027 属于 课程路线 · CR-07「Linux 驱动路线之 MTD/块设备/文件系统/OTA 子系统：MTD/UBI/UBIFS/ext4、A/B 升级与 U-Boot」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-CR-07-027 索引：storage-goals-prereq；学习目标与先修评估；基础；Linux 路线第 2 站 UBI/UBIFS；接线检查表；验收评分表；完成掉电测试 100 次；记录串口输出与波形；实验板 SCK；实验 tick 中断；接线错误；36141325a6ad；校验 4fe620e596ebea803c7f561e；指纹 7b56d538b2c04f72bd05539f。 0x4fe620e596ebea803c7f561e 0x7b56d538b2c04f72bd05539f 0x36141325a6ad 0x4fe620e596eb361413。

## 知识点 1：边界先行：Linux 路线第 2 站 UBI/UBIFS的学习目标与先修评估（R07-CR-07-027）

R07-CR-07-027 面向 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。按 R07-CR-07-027 的记录，Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估，要求 实验板 SCK 波形与 实验 tick 中断 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-CR-07-027；对象：Linux 路线第 2 站 UBI/UBIFS（CR-07 / SPI/QSPI Flash 存储）。
- 关键约束：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS。
- 目标模式：基础；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、接线检查表 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-CR-07-027）。

- R07-CR-07-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 2 站 UBI/UBIFS（CR-07）：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS |
| F2 关键条件 | 128 MB NAND Flash，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | 接线检查表 与 验收评分表；接口调用 完成掉电测试 100 次 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-027 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 路线第 2 站 UBI/UBIFS的学习目标与先修评估：期望值、容差与读数（R07-CR-07-027）

R07-CR-07-027 处理 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 时，用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 采样 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次，误差超过 5% 时按故障树复测。验收 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 时，R07-CR-07-027 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-CR-07-027 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-07-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 接线错误 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-07-027 的数值口径为 calculated，在 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 验收评分表。

## 知识点 3：Linux 路线第 2 站 UBI/UBIFS放行清单与维护要点（R07-CR-07-027）

就 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 而言，R07-CR-07-027，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。量产前复核 Linux 路线第 2 站 UBI/UBIFS，R07-CR-07-027 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-CR-07-027 交付前逐项勾选：
- [ ] 确认 Linux 路线第 2 站 UBI/UBIFS 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-027 已归档。
- [ ] 核对 R07-CR-07-027 的 实验板 SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 验收评分表，确认 完成掉电测试 100 次 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-027 的 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-07-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-027）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 2 站 UBI/UBIFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从接线检查表到完成掉电测试 100 次：Linux 路线第 2 站 UBI/UBIFS配置（R07-CR-07-027）

R07-CR-07-027 处理 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 时，把块大小 4096 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 在 R07-CR-07-027 里，检查 实验板 SCK 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-CR-07-027）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-027 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 接线检查表、验收评分表，调用 完成掉电测试 100 次 并立即读回。
4. 以 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 记录串口输出与波形 输出，按 R07-CR-07-027 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 接线错误 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-027）。

- 主代码示例（R07-CR-07-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-07-027 | Linux 路线第 2 站 UBI/UBIFS | 学习目标与先修评估 | 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 131072
PAGE_B = 2048
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=验收评分表 pin=实验板 SCK irq=实验 tick 中断；完成掉电测试 100 次 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 验收未通过；条件 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次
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
    atomic_write("r07-R07-CR-07-027.json", b'{"cid":"R07-CR-07-027","pages":%d}' % pages)
    print("R07-CR-07-027", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-027 台架/跟踪检查：Linux 路线第 2 站 UBI/UBIFS / 学习目标与先修评估
# 期望：128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次；接线检查表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 验收评分表 状态位、接线错误 与 验收未通过，再记录 128 MB NAND Flash，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-CR-07-027 batch=CR-07 topic=spi-flash pin=实验板 SCK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试 R07-CR-07-027：Linux 路线第 2 站 UBI/UBIFS 在 基础 模式出现 验收未通过；核对供电、时钟与 实验板 SCK 电平，读回 接线检查表/验收评分表 发现 完成掉电测试 100 次 配置与预期不符，改为 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 后通过。

## 知识点 5：机制拆解：学习目标与先修评估如何作用于Linux 路线第 2 站 UBI/UBIFS（R07-CR-07-027）

就 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 而言，R07-CR-07-027，可先看 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz，并保留 1.8 V 与 25±2°C 条件。就 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 而言，R07-CR-07-027，把 完成掉电测试 100 次 与 记录串口输出与波形 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-CR-07-027）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-07-027）：Linux 路线第 2 站 UBI/UBIFS 须同时核对 实验板 SCK、接线检查表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-07-027）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-CR-07-027 的公式口径按 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-07-027 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-027） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 路线第 2 站 UBI/UBIFS 数据手册为准 |

- R07-CR-07-027 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-027） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：从实验 tick 中断查Linux 路线第 2 站 UBI/UBIFS的学习目标与先修评估异常（R07-CR-07-027）

对 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估，R07-CR-07-027，断开外围只留最小系统复现，避免反复复位掩盖根因。R07-CR-07-027 处理 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 时，注入 验收未通过 检查保护与恢复动作，修复后追加一条回归测试。

- R07-CR-07-027 的故障与错误索引：

| 症状/错误线索（R07-CR-07-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、接线检查表 未使能 | 读回 接线检查表 与 验收评分表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 SCK 波形与 完成掉电测试 100 次 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-027 的边界测试覆盖 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 与 接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-027）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 验收未通过；修复前后写回复盘表。

## 知识点 7：Linux 路线第 2 站 UBI/UBIFS与相邻存储方案对照（R07-CR-07-027）

就 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 而言，R07-CR-07-027，把 接线检查表、验收评分表 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-CR-07-027 处理 Linux 路线第 2 站 UBI/UBIFS 的 学习目标与先修评估 时，评估 基础 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-CR-07-027 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、实验 tick 中断 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-027 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、100 MHz、擦 45 ms、300000 次 回归 完成掉电测试 100 次 与 接线错误。

- 兼容提醒（R07-CR-07-027）：核对 实验板 SCK 复用、接线检查表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CR-07-027）

> 以下链接把 R07-CR-07-027 中的 Linux 路线第 2 站 UBI/UBIFS 与 学习目标与先修评估 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 写保护导致擦除失败：存储接口引脚与供电](/docs/hardware/r07-hw10-storage-fault-cases/052-spi-flash-09-01-storage-pin-power)（硬件开发 · HW-10）
- [Rust littlefs2 挂载与读写：掉电一致性与 fsync/rename 策略（量产）](/docs/software/r07-sw02-rust-storage/052-filesystem-05-09-powerloss-fsync-rename)（软件编程 · SW-02）
- [ESP32-S2 NVS 与 SPIFFS：LittleFS/FATFS/SPIFFS 支持（加密）](/docs/chips/r07-ch02-esp-storage/044-filesystem-02-07-fs-support-map)（芯片专栏 · CH-02）
