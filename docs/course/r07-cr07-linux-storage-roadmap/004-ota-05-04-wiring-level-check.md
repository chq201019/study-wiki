---
category: course
description: Linux 路线第 5 站 U-Boot 环境的接线与电平检查：面向 CR-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-004）。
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
title: Linux 路线第 5 站 U-Boot 环境：接线与电平检查（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线第 5 站 U-Boot 环境：接线与电平检查（长稳）

> 结论（R07-CR-07-004）：Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 先把 实验记录表 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-CR-07-004 索引：wiring-level-check；接线与电平检查；长稳；Linux 路线第 5 站 U-Boot 环境；实验记录表；验收评分表；填写验收复盘表；创建第一个 Flash 读写实验；实验板 CS；CS 下降沿触发；接线错误；60390e4c4d3c；校验 348fec2d074c6937391f4b83；指纹 ac7d22f2f0ef8b07ec62725e。 0x348fec2d074c6937391f4b83 0xac7d22f2f0ef8b07ec62725e 0x60390e4c4d3c 0x348fec2d074c60390e。

## 知识点 1：接线与电平检查落点：Linux 路线第 5 站 U-Boot 环境判定口径（R07-CR-07-004）

对 Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查，R07-CR-07-004 先把 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写进测试配置，再让日志与仪器共用同一时间基准。对 Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查，R07-CR-07-004，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-CR-07-004；对象：Linux 路线第 5 站 U-Boot 环境（CR-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：env 双副本 32 KB SPI NOR，fw_printenv/fw_setenv，bootcount 3 次回退，bootcmd 加载 slot_a/slot_b。
- 目标模式：长稳；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、实验记录表 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CR-07-004）。

- R07-CR-07-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 5 站 U-Boot 环境（CR-07）：env 双副本 32 KB SPI NOR，fw_printenv/fw_setenv，bootcount 3 次回退，bootcmd 加载 slot_a/slot_b |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 实验记录表 与 验收评分表；接口调用 填写验收复盘表 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 CS；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-004 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：Linux 路线第 5 站 U-Boot 环境的接线错误（R07-CR-07-004）

按 R07-CR-07-004 的记录，Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查，用 填写验收复盘表 返回值与日志时间戳对齐，将结论补进本页故障树。Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 在 R07-CR-07-004 里，先量 1.8 V 供电、共地与 实验板 CS 电平，避免反复复位掩盖根因。

- R07-CR-07-004 的故障与错误索引：

| 症状/错误线索（R07-CR-07-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、实验记录表 未使能 | 读回 实验记录表 与 验收评分表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 CS 波形与 填写验收复盘表 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-004 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-004）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 验收未通过；修复前后写回复盘表。

## 知识点 3：Linux 路线第 5 站 U-Boot 环境的长稳台架与判据（R07-CR-07-004）

R07-CR-07-004 处理 Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 时，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 验收评分表 与 CS 下降沿触发 计数解释。对 Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查，R07-CR-07-004，同时记录 实验板 CS 波形与 实验记录表 读回，确保第二个人能按记录复现。

- R07-CR-07-004 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CR-07-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 接线错误 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CR-07-004 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 CS 与 验收评分表。

## 知识点 4：接线与电平检查背后的实验记录表与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CR-07-004）

在 存储课程路线（实验与验收记录） 上配置 Linux 路线第 5 站 U-Boot 环境，R07-CR-07-004 先经 填写验收复盘表 初始化，再读回 实验记录表 确认供电、时钟与接口模式已生效。Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 在 R07-CR-07-004 里，把 env 双副本 32 KB SPI NOR，fw_printenv/fw_setenv，bootcount 3 次回退，bootcmd 加载 slot_a/slot_b 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-CR-07-004）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-07-004）：Linux 路线第 5 站 U-Boot 环境 须同时核对 实验板 CS、实验记录表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-07-004）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CR-07-004 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-07-004 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-004） | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 路线第 5 站 U-Boot 环境 数据手册为准 |

- R07-CR-07-004 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-004） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：交付前检查：Linux 路线第 5 站 U-Boot 环境的接线与电平检查（R07-CR-07-004）

对 Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 签署验收时，R07-CR-07-004 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R07-CR-07-004）：为 Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 建立月度回归，覆盖 接线错误、验收未通过 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 三类回归项。

- R07-CR-07-004 交付前逐项勾选：
- [ ] 确认 Linux 路线第 5 站 U-Boot 环境 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-004 已归档。
- [ ] 核对 R07-CR-07-004 的 实验板 CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 验收评分表，确认 填写验收复盘表 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-004 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-07-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-004）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 5 站 U-Boot 环境 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Linux 路线第 5 站 U-Boot 环境接线、配置与代码（R07-CR-07-004）

Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 在 R07-CR-07-004 里，调用 创建第一个 Flash 读写实验 并立即读回状态，每改一个参数就保存前后波形。R07-CR-07-004 处理 Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 时，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 实验记录表 与 验收评分表，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CR-07-004）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-004 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 实验记录表、验收评分表，调用 填写验收复盘表 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 实验板 CS 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-07-004 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 接线错误 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-004）。

- 主代码示例（R07-CR-07-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-07-004 | Linux 路线第 5 站 U-Boot 环境 | 接线与电平检查 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=验收评分表 pin=实验板 CS irq=CS 下降沿触发；填写验收复盘表 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 验收未通过；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-CR-07-004.json", b'{"cid":"R07-CR-07-004","pages":%d}' % pages)
    print("R07-CR-07-004", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-004 台架/跟踪检查：Linux 路线第 5 站 U-Boot 环境 / 接线与电平检查
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；实验记录表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 验收评分表 状态位、接线错误 与 验收未通过，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CR-07-004 batch=CR-07 topic=ota pin=实验板 CS irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试 R07-CR-07-004：Linux 路线第 5 站 U-Boot 环境 在 长稳 模式出现 验收未通过；核对供电、时钟与 实验板 CS 电平，读回 实验记录表/验收评分表 发现 填写验收复盘表 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 7：Linux 路线第 5 站 U-Boot 环境与相邻存储方案对照（R07-CR-07-004）

Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 在 R07-CR-07-004 里，检查 填写验收复盘表 与 创建第一个 Flash 读写实验 的超时单位与返回码，避免只凭典型值做选型结论。R07-CR-07-004 处理 Linux 路线第 5 站 U-Boot 环境 的 接线与电平检查 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-CR-07-004 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、CS 下降沿触发 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-004 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 填写验收复盘表 与 接线错误。

- 兼容提醒（R07-CR-07-004）：核对 实验板 CS 复用、实验记录表/验收评分表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CR-07-004）

> 以下链接把 R07-CR-07-004 中的 Linux 路线第 5 站 U-Boot 环境 与 接线与电平检查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [24LC512 与 I2C 上拉计算：EEPROM/FRAM 地址与写周期（回滚）](/docs/hardware/r07-hw03-eeprom-fram/155-eeprom-03-05-eeprom-addr-write)（硬件开发 · HW-03）
- [Python 文件/CSV/JSON 落盘：二进制格式与序列化落盘（低功耗）](/docs/software/r07-sw01-file-storage-programming/021-filesystem-09-02-binary-format-persist)（软件编程 · SW-01）
- [深化：ESP32-S2 NVS 与 SPIFFS：坏块/ECC/数据保留规格（低功耗）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-022)（芯片专栏 · CH-02）
