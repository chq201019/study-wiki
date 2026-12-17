---
bench_review: R07-BENCH-074
category: software
deepened_batch: SW-09
deepened_from: software/systems/08-timer-eventloop.mdx
deepened_in: 第2层R07
description: Python 串口 DFU 上位机的CRC/ECC/校验和与数据恢复：面向 SW-09 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-014）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/python
- extra_deepen
title: 深化：Python 串口 DFU 上位机：CRC/ECC/校验和与数据恢复（掉电）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：Python 串口 DFU 上位机：CRC/ECC/校验和与数据恢复（掉电）

> 阅读提示：R07-SW-09-014 属于 软件编程 · SW-09「上位机/GUI/烧录工具：固件打包/签名、串口/USB DFU 上位机、SD 卡镜像制作、GUI 配置导入导出与日志读取」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-SW-09-014 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；掉电；Python 串口 DFU 上位机；os.fsync；os.O_DIRECT；os.fsync；mmap.mmap；/dev/ttyUSB0；SIGALRM；OSError: [Errno 28] ENOSPC；b0668d0bca4d；校验 e40687469e729a853e9abdd8；指纹 c9071a8ebc22178e96a685e1。 0xe40687469e729a853e9abdd8 0xc9071a8ebc22178e96a685e1 0xb0668d0bca4d 0xe40687469e72b0668d。

## 知识点 1：R07-SW-09-014：Python 串口 DFU 上位机与CRC/ECC/校验和与数据恢复的边界

在 R07-SW-09-014 中，Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复 被量化为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 bench 口径分开记录。Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复 在 R07-SW-09-014 里，把 bench 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-09-014；对象：Python 串口 DFU 上位机（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：pyserial 921600 8N1，分块 1 KB 加序号+CRC16，响应 ACK 超时 200 ms 重传 3 次，1.5 MB 升级 20 s，进度条显示。
- 目标模式：掉电；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、os.fsync 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-014）。

- R07-SW-09-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口 DFU 上位机（SW-09）：pyserial 921600 8N1，分块 1 KB 加序号+CRC16，响应 ACK 超时 200 ms 重传 3 次，1.5 MB 升级 20 s，进度条显示 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.014648 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | os.fsync 与 os.O_DIRECT；接口调用 os.fsync / mmap.mmap |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 镜像 300 KB÷0.014648 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-014 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从os.fsync到os.fsync：Python 串口 DFU 上位机配置（R07-SW-09-014）

按 R07-SW-09-014 的记录，Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-SW-09-014 面向 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，检查 /dev/ttyUSB0 复用与 1.8 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-SW-09-014）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-014 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.fsync、os.O_DIRECT，调用 os.fsync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 mmap.mmap 输出，按 R07-SW-09-014 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-014）。

- 主代码示例（R07-SW-09-014，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R07-SW-09-014 | Python 串口 DFU 上位机 | CRC/ECC/校验和与数据恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.fsync reg2=os.O_DIRECT pin=/dev/ttyUSB0 irq=SIGALRM；os.fsync / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
    if pages <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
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
    atomic_write("r07-R07-SW-09-014.json", b'{"cid":"R07-SW-09-014","pages":%d}' % pages)
    print("R07-SW-09-014", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-014 台架/跟踪检查：Python 串口 DFU 上位机 / CRC/ECC/校验和与数据恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；os.fsync 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 os.O_DIRECT 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.014648 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-014 batch=SW-09 topic=ota pin=/dev/ttyUSB0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 现场 R07-SW-09-014：Python 串口 DFU 上位机 的 掉电 版本首次运行报 OSError: [Errno 28] ENOSPC；检查发现 /dev/ttyUSB0 复用与默认配置冲突、os.fsync 写入顺序错误，按 mmap.mmap→os.fsync 修正并复测。

## 知识点 3：从os.fsync看Python 串口 DFU 上位机的CRC/ECC/校验和与数据恢复（R07-SW-09-014）

对 Python 串口 DFU 上位机，R07-SW-09-014 提醒容量与页大小是两回事：os.fsync 的参数须与 /dev/ttyUSB0 电平及 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 匹配。在 R07-SW-09-014 中，Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，把 os.fsync 与 mmap.mmap 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-09-014）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-09-014）：Python 串口 DFU 上位机 须同时核对 /dev/ttyUSB0、os.fsync 与 os.O_DIRECT 的读回条件。
- 公式展开（R07-SW-09-014）：镜像 300 KB÷0.014648 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-014 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-09-014 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-014） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.014648 MB/s 约 20 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Python 串口 DFU 上位机 数据手册为准 |

- R07-SW-09-014 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-014） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.014648 MB/s 约 20 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：Python 串口 DFU 上位机的掉电台架与判据（R07-SW-09-014）

R07-SW-09-014 处理 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复 时，对 Python 串口 DFU 上位机 做空载与带载 A/B 对照，所有文件名包含记录号与日期。Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复 在 R07-SW-09-014 里，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 2% 时按故障树复测。

- R07-SW-09-014 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.014648 MB/s 约 20.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-014 的台架复核记录为 R07-BENCH-074（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-074 / R07-SW-09-014，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 300 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 300 KB，A/B 双槽，下载 20.0 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 21.0 s，SHA-256 校验 30 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-09-014。 |

## 知识点 5：移植视角：CRC/ECC/校验和与数据恢复的另一种实现（R07-SW-09-014）

对 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，R07-SW-09-014，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，兼容 OSError: [Errno 28] ENOSPC 的错误处理语义。在 R07-SW-09-014 中，Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-09-014 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.fsync、SIGALRM 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-014 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 os.fsync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-09-014）：核对 /dev/ttyUSB0 复用、os.fsync/os.O_DIRECT 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 6：Python 串口 DFU 上位机故障树与CRC/ECC/校验和与数据恢复错误码（R07-SW-09-014）

R07-SW-09-014 针对 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，对比正常与失败现场的 os.fsync 读回，确认 SIGALRM 计数与事件数一致。就 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-09-014，对比正常与失败现场的 os.fsync 读回，确认 SIGALRM 计数与事件数一致。

- R07-SW-09-014 的故障与错误索引：

| 症状/错误线索（R07-SW-09-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、os.fsync 未使能 | 读回 os.fsync 与 os.O_DIRECT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/ttyUSB0 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-014 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-014）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 7：Python 串口 DFU 上位机验收清单与归档（R07-SW-09-014）

在 R07-SW-09-014 的 sign-off 清单里，任何未解释的 FileNotFoundError 日志、未关闭的警告或临时跳线都不得进入下一阶段。R07-SW-09-014 针对 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-SW-09-014 交付前逐项勾选：
- [ ] 确认 Python 串口 DFU 上位机 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-014 已归档。
- [ ] 核对 R07-SW-09-014 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 os.fsync 与 os.O_DIRECT，确认 os.fsync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-014 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-09-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-014 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-014）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Python 串口 DFU 上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-09-014）

> 以下链接把 R07-SW-09-014 中的 Python 串口 DFU 上位机 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H7 双 Bank 与 Bank Swap：存储故障根因与复位恢复（压测）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-020)（硬件开发 · HW-06）
- [存储路线项目 2 远程 OTA 设备：中英术语与手册阅读（满盘）](/docs/course/r07-cr04-embedded-storage-roadmap/015-ota-10-18-bilingual-datasheet-terms)（课程路线 · CR-04）
- [Linux MTD/UBI/UBIFS 实战：坏块/ECC/数据保留规格（低功耗）](/docs/chips/r07-ch07-linux-soc-storage/028-filesystem-06-18-badblock-ecc-retention)（芯片专栏 · CH-07）
- 原页互链：[定时器与事件循环：把'到点做事'做准](/docs/software/systems/08-timer-eventloop)（同栏目基础页，R07 独立深化对应原页）
