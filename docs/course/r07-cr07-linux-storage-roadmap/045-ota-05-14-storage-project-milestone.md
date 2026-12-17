---
category: course
description: Linux 路线第 5 站 U-Boot 环境的项目里程碑与作品：面向 CR-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-045）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/course
- new
title: Linux 路线第 5 站 U-Boot 环境：项目里程碑与作品（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线第 5 站 U-Boot 环境：项目里程碑与作品（回滚）

> 先看结论：Linux 路线第 5 站 U-Boot 环境 做 项目里程碑与作品 时，先量 实验板 MISO 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 故障复盘表/验收评分表 确认配置已生效（R07-CR-07-045）。

R07-CR-07-045 索引：storage-project-milestone；项目里程碑与作品；回滚；Linux 路线第 5 站 U-Boot 环境；故障复盘表；验收评分表；填写验收复盘表；创建第一个 Flash 读写实验；实验板 MISO；实验 tick 中断；挂载失败告警；b5f766ebe808；校验 2a2c7ba307c7ebcacb1c0aa3；指纹 1da8ff0e55127dfbeb6427f3。 0x2a2c7ba307c7ebcacb1c0aa3 0x1da8ff0e55127dfbeb6427f3 0xb5f766ebe808 0x2a2c7ba307c7b5f766。

## 知识点 1：Linux 路线第 5 站 U-Boot 环境 · 项目里程碑与作品：回滚结论与边界（R07-CR-07-045）

R07-CR-07-045 把 Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。R07-CR-07-045 处理 Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-CR-07-045；对象：Linux 路线第 5 站 U-Boot 环境（CR-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：env 双副本 32 KB SPI NOR，fw_printenv/fw_setenv，bootcount 3 次回退，bootcmd 加载 slot_a/slot_b。
- 目标模式：回滚；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、故障复盘表 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CR-07-045）。

- R07-CR-07-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 5 站 U-Boot 环境（CR-07）：env 双副本 32 KB SPI NOR，fw_printenv/fw_setenv，bootcount 3 次回退，bootcmd 加载 slot_a/slot_b |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 故障复盘表 与 验收评分表；接口调用 填写验收复盘表 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-045 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 路线第 5 站 U-Boot 环境接线、配置与代码（R07-CR-07-045）

R07-CR-07-045 面向 Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品，先执行 填写验收复盘表 完成最小初始化，将结果写入验收记录与归档。Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品 在 R07-CR-07-045 里，按 回滚 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CR-07-045）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-045 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 故障复盘表、验收评分表，调用 填写验收复盘表 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-07-045 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 挂载失败告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-045）。

- 主代码示例（R07-CR-07-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-07-045 | Linux 路线第 5 站 U-Boot 环境 | 项目里程碑与作品 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=故障复盘表 reg2=验收评分表 pin=实验板 MISO irq=实验 tick 中断；填写验收复盘表 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-CR-07-045.json", b'{"cid":"R07-CR-07-045","pages":%d}' % pages)
    print("R07-CR-07-045", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-045 台架/跟踪检查：Linux 路线第 5 站 U-Boot 环境 / 项目里程碑与作品
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；故障复盘表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 验收评分表 状态位、挂载失败告警 与 验收未通过，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CR-07-045 batch=CR-07 topic=ota pin=实验板 MISO irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试 R07-CR-07-045：Linux 路线第 5 站 U-Boot 环境 在 回滚 模式出现 验收未通过；核对供电、时钟与 实验板 MISO 电平，读回 故障复盘表/验收评分表 发现 填写验收复盘表 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 3：项目里程碑与作品最终检查：Linux 路线第 5 站 U-Boot 环境（R07-CR-07-045）

按 R07-CR-07-045 的记录，Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。对 Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品，R07-CR-07-045，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-CR-07-045 交付前逐项勾选：
- [ ] 确认 Linux 路线第 5 站 U-Boot 环境 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-045 已归档。
- [ ] 核对 R07-CR-07-045 的 实验板 MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 故障复盘表 与 验收评分表，确认 填写验收复盘表 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-045 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-07-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-045）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 5 站 U-Boot 环境 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux 路线第 5 站 U-Boot 环境：故障定位与保护动作（R07-CR-07-045）

就 Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品 而言，R07-CR-07-045，对比正常与失败现场的 故障复盘表 读回，记录恢复时间与损失数据范围。Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品 在 R07-CR-07-045 里，注入 验收未通过 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-CR-07-045 的故障与错误索引：

| 症状/错误线索（R07-CR-07-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、故障复盘表 未使能 | 读回 故障复盘表 与 验收评分表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 MISO 波形与 填写验收复盘表 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-045 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-045）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 5：Linux 路线第 5 站 U-Boot 环境的回滚台架与判据（R07-CR-07-045）

在 R07-CR-07-045 的复核表里，Linux 路线第 5 站 U-Boot 环境 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。对 Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品，R07-CR-07-045，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-CR-07-045 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CR-07-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 挂载失败告警 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CR-07-045 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 验收评分表。

## 知识点 6：Linux 路线第 5 站 U-Boot 环境原理：项目里程碑与作品与验收评分表（R07-CR-07-045）

就 Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品 而言，R07-CR-07-045，可先看 课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms，并保留 5.0 V 与 25±2°C 条件。按 R07-CR-07-045 的记录，Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品，把 env 双副本 32 KB SPI NOR，fw_printenv/fw_setenv，bootcount 3 次回退，bootcmd 加载 slot_a/slot_b 映射到块设备接口，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CR-07-045）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-07-045）：Linux 路线第 5 站 U-Boot 环境 须同时核对 实验板 MISO、故障复盘表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-07-045）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CR-07-045 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-07-045 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-045） | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 路线第 5 站 U-Boot 环境 数据手册为准 |

- R07-CR-07-045 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-045） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：Linux 路线第 5 站 U-Boot 环境与相邻存储方案对照（R07-CR-07-045）

对照实验 R07-CR-07-045 显示，Linux 路线第 5 站 U-Boot 环境 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。R07-CR-07-045 处理 Linux 路线第 5 站 U-Boot 环境 的 项目里程碑与作品 时，检查 填写验收复盘表 与 创建第一个 Flash 读写实验 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-CR-07-045 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 故障复盘表、实验 tick 中断 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-045 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 填写验收复盘表 与 挂载失败告警。

- 兼容提醒（R07-CR-07-045）：核对 实验板 MISO 复用、故障复盘表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CR-07-045）

> 以下链接把 R07-CR-07-045 中的 Linux 路线第 5 站 U-Boot 环境 与 项目里程碑与作品 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI PSRAM 与存储总线共享：存储测试点与仪器探头（清单）](/docs/hardware/r07-hw07-external-usb-storage/024-spi-flash-06-16-storage-testpoint-probe)（硬件开发 · HW-07）
- [POSIX open/read/write/pwrite 入门：掉电一致性与 fsync/rename 策略（对照）](/docs/software/r07-sw01-file-storage-programming/133-filesystem-01-09-powerloss-fsync-rename)（软件编程 · SW-01）
- [nRF54L15 MCUboot 与 OTA：分区表与双 Bank 启动（验收）](/docs/chips/r07-ch04-nrf-storage/028-ota-09-06-partition-dualbank-map)（芯片专栏 · CH-04）
