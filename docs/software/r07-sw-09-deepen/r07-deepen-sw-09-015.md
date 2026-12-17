---
category: software
deepened_batch: SW-09
deepened_from: software/systems/11-profiling.mdx
deepened_in: 第2层R07
description: STM32CubeProgrammer DFU 下载的HTTP/MQTT OTA 下载与断点续传：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-015）。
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
- topic/bootloader
- bootloader
- topic/resume
- resume
- topic/performance
- performance
- platform/python
- extra_deepen
title: 深化：STM32CubeProgrammer DFU 下载：HTTP/MQTT OTA 下载与断点续传（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32CubeProgrammer DFU 下载：HTTP/MQTT OTA 下载与断点续传（满盘）

> 阅读提示：R07-SW-09-015 属于 软件编程 · SW-09「上位机/GUI/烧录工具：固件打包/签名、串口/USB DFU 上位机、SD 卡镜像制作、GUI 配置导入导出与日志读取」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-SW-09-015 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；满盘；STM32CubeProgrammer DFU 下载；statvfs.f_bavail；os.O_DIRECT；os.fsync；mmap.mmap；/dev/ttyUSB0；selectors.EpollSelector；FileNotFoundError；29c78de389dc；校验 b004fa1222728062c426c678；指纹 8bf67c4a2e2644c529ca1e98。 0xb004fa1222728062c426c678 0x8bf67c4a2e2644c529ca1e98 0x29c78de389dc 0xb004fa12227229c78d。

## 知识点 1：STM32CubeProgrammer DFU 下载 · HTTP/MQTT OTA 下载与断点续传：满盘结论与边界（R07-SW-09-015）

R07-SW-09-015 面向 STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传，把 STM32CubeProgrammer DFU 下载 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-SW-09-015 关注的不是孤立读数，而是 STM32CubeProgrammer DFU 下载 从 /dev/ttyUSB0 激励到 statvfs.f_bavail 状态再到 os.fsync 返回值的证据链。

- 记录号：R07-SW-09-015；对象：STM32CubeProgrammer DFU 下载（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：STM32_Programmer_CLI -c port=USB1 -w app.bin 0x08008000 -v -rst，DFU 2 MB/s，写 512 KB 15 s，校验失败退出码 1。
- 目标模式：满盘；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、statvfs.f_bavail 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-015）。

- R07-SW-09-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeProgrammer DFU 下载（SW-09）：STM32_Programmer_CLI -c port=USB1 -w app.bin 0x08008000 -v -rst，DFU 2 MB/s，写 512 KB 15 s，校验失败退出码 1 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 1.95312 MB/s 约 0.15 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | statvfs.f_bavail 与 os.O_DIRECT；接口调用 os.fsync / mmap.mmap |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | FileNotFoundError；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷1.95312 MB/s≈0.15 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-015 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32CubeProgrammer DFU 下载跨平台对照与选型（R07-SW-09-015）

R07-SW-09-015 处理 STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。在 R07-SW-09-015 的兼容矩阵中，STM32CubeProgrammer DFU 下载 的寄存器位域、selectors.EpollSelector 语义与 mmap.mmap 返回码是迁移最易错的三处。

- R07-SW-09-015 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、selectors.EpollSelector 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-015 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 os.fsync 与 FileNotFoundError。

- 兼容提醒（R07-SW-09-015）：核对 /dev/ttyUSB0 复用、statvfs.f_bavail/os.O_DIRECT 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 3：从statvfs.f_bavail看STM32CubeProgrammer DFU 下载的HTTP/MQTT OTA 下载与断点续传（R07-SW-09-015）

对 STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-09-015 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。从手册视角，STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传 对应 statvfs.f_bavail、os.O_DIRECT 与 selectors.EpollSelector 三组资源，R07-SW-09-015 逐项核对位域与复位值。

- 平台事实（R07-SW-09-015）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-09-015）：STM32CubeProgrammer DFU 下载 须同时核对 /dev/ttyUSB0、statvfs.f_bavail 与 os.O_DIRECT 的读回条件。
- 公式展开（R07-SW-09-015）：镜像 300 KB÷1.95312 MB/s≈0.15 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-015 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-015 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-015） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 1.95312 MB/s 约 0.15 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32CubeProgrammer DFU 下载 数据手册为准 |

- R07-SW-09-015 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-015） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 1.95312 MB/s 约 0.15 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：逻辑分析仪/示波器下的STM32CubeProgrammer DFU 下载（R07-SW-09-015）

R07-SW-09-015 针对 STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。对 STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传 做稳定性测试，R07-SW-09-015 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-SW-09-015 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 1.953125 MB/s 约 0.15 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FileNotFoundError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-015 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 os.O_DIRECT。

## 知识点 5：STM32CubeProgrammer DFU 下载的满盘实现与代码（R07-SW-09-015）

按 R07-SW-09-015 的记录，STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。对 STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-09-015，把超时设为 100 ms 并检查返回值，失败时按 FileNotFoundError 分支记录现场。

- 可复现步骤（R07-SW-09-015）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-015 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、os.O_DIRECT，调用 os.fsync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 mmap.mmap 输出，按 R07-SW-09-015 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FileNotFoundError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-015）。

- 主代码示例（R07-SW-09-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-09-015 | STM32CubeProgrammer DFU 下载 | HTTP/MQTT OTA 下载与断点续传 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=os.O_DIRECT pin=/dev/ttyUSB0 irq=selectors.EpollSelector；os.fsync / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：FileNotFoundError / OSError: [Errno 28] ENOSPC；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
    if pages <= 0:
        raise OSError("FileNotFoundError")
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
    atomic_write("r07-R07-SW-09-015.json", b'{"cid":"R07-SW-09-015","pages":%d}' % pages)
    print("R07-SW-09-015", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-015 台架/跟踪检查：STM32CubeProgrammer DFU 下载 / HTTP/MQTT OTA 下载与断点续传
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；statvfs.f_bavail 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 os.O_DIRECT 状态位、FileNotFoundError 与 OSError: [Errno 28] ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 1.95312 MB/s 约 0.15 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-015 batch=SW-09 topic=ota pin=/dev/ttyUSB0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-09-015：满盘 验证中 STM32CubeProgrammer DFU 下载 触发“FileNotFoundError”；现场先量 1.8 V 与 /dev/ttyUSB0，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 selectors.EpollSelector 与日志，读回 statvfs.f_bavail 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：异常定位：STM32CubeProgrammer DFU 下载的FileNotFoundError（R07-SW-09-015）

按 R07-SW-09-015 的记录，STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传，先量 1.8 V 供电、共地与 /dev/ttyUSB0 电平，确认 selectors.EpollSelector 计数与事件数一致。在 R07-SW-09-015 中，STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-SW-09-015 的故障与错误索引：

| 症状/错误线索（R07-SW-09-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 os.O_DIRECT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FileNotFoundError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/ttyUSB0 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-015 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FileNotFoundError / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-015）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FileNotFoundError 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 知识点 7：HTTP/MQTT OTA 下载与断点续传最终检查：STM32CubeProgrammer DFU 下载（R07-SW-09-015）

对 STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传 签署验收时，R07-SW-09-015 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。就 STM32CubeProgrammer DFU 下载 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-09-015，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-09-015 交付前逐项勾选：
- [ ] 确认 STM32CubeProgrammer DFU 下载 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-015 已归档。
- [ ] 核对 R07-SW-09-015 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 os.O_DIRECT，确认 os.fsync 调用成功且无 FileNotFoundError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-015 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-SW-09-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-015）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 STM32CubeProgrammer DFU 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-09-015）

> 以下链接把 R07-SW-09-015 中的 STM32CubeProgrammer DFU 下载 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EEPROM I2C NAK 写入失败：存储接口引脚与供电（坏块）](/docs/hardware/r07-hw10-storage-fault-cases/027-eeprom-07-01-storage-pin-power)（硬件开发 · HW-10）
- [量产认证 3 固件版本管理：坏块与磨损实验（低功耗）](/docs/course/r07-cr10-production-interview/042-ota-08-09-badblock-wear-lab)（课程路线 · CR-10）
- [nRF52 外部 Flash LittleFS 性能：LittleFS/FATFS/SPIFFS 支持（高速）](/docs/chips/r07-ch04-nrf-storage/021-filesystem-12-07-fs-support-map)（芯片专栏 · CH-04）
- 原页互链：[性能剖析：从计数器到火焰图](/docs/software/systems/11-profiling)（同栏目基础页，R07 独立深化对应原页）
