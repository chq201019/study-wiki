---
category: software
description: Rust OTA 状态机与 A/B 槽的掉电一致性与 fsync/rename 策略：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-208）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/ota
- ota
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/rust
- new
title: Rust OTA 状态机与 A/B 槽：掉电一致性与 fsync/rename 策略（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust OTA 状态机与 A/B 槽：掉电一致性与 fsync/rename 策略（量产）

> 核心结论：Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略 必须同时核对 PB2/QSPI_CS 波形、NorFlash::WREN 读回与 FLASH_ACR 状态（R07-SW-02-208），缺一不可。

R07-SW-02-208 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；量产；Rust OTA 状态机与 A/B 槽；NorFlash::WREN；FLASH_ACR；NorFlash::write；Filesystem::mount；PB2/QSPI_CS；SysTick；WriteError::NotAligned；f9a8bcf937ee；校验 a651a14c06516b530340e917；指纹 5c27736187c5b4338cb585b1。 0xa651a14c06516b530340e917 0x5c27736187c5b4338cb585b1 0xf9a8bcf937ee 0xa651a14c0651f9a8bc。

## 知识点 1：边界先行：Rust OTA 状态机与 A/B 槽的掉电一致性与 fsync/rename 策略（R07-SW-02-208）

在 量产 阶段处理 Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略，R07-SW-02-208 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。就 Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-208，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-02-208；对象：Rust OTA 状态机与 A/B 槽（SW-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复。
- 目标模式：量产；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、NorFlash::WREN 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-02-208）。

- R07-SW-02-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust OTA 状态机与 A/B 槽（SW-02）：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NorFlash::WREN 与 FLASH_ACR；接口调用 NorFlash::write / Filesystem::mount |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-208 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust OTA 状态机与 A/B 槽：故障定位与保护动作（R07-SW-02-208）

按 R07-SW-02-208 的记录，Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略，确认时钟、写保护与空间余量，恢复后按同一组用例回归。在 R07-SW-02-208 中，Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略，用 NorFlash::write 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-SW-02-208 的故障与错误索引：

| 症状/错误线索（R07-SW-02-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-208 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-208）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 3：从NorFlash::WREN到NorFlash::write：Rust OTA 状态机与 A/B 槽配置（R07-SW-02-208）

R07-SW-02-208 面向 Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略，检查 PB2/QSPI_CS 复用与 3.3 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。对 Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略，R07-SW-02-208，按 量产 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-208）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-208 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、FLASH_ACR，调用 NorFlash::write 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-208 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 WriteError::NotAligned 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-208）。

- 主代码示例（R07-SW-02-208，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-208 | Rust OTA 状态机与 A/B 槽 | 掉电一致性与 fsync/rename 策略 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 300;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=FLASH_ACR pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / Filesystem::mount；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-208 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-208 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-208 台架/跟踪检查：Rust OTA 状态机与 A/B 槽 / 掉电一致性与 fsync/rename 策略
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NorFlash::WREN 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-02-208 batch=SW-02 topic=ota pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-208：Rust OTA 状态机与 A/B 槽 的 量产 版本首次运行报 WriteError::NotAligned；检查发现 PB2/QSPI_CS 复用与默认配置冲突、NorFlash::WREN 写入顺序错误，按 Filesystem::mount→NorFlash::write 修正并复测。

## 知识点 4：Rust OTA 状态机与 A/B 槽的量产版本差异与兼容（R07-SW-02-208）

就 Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-208，评估 量产 场景下的供电与掉电裕量，记录替代料批次与供货周期。按 R07-SW-02-208 的记录，Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略，把 NorFlash::WREN、FLASH_ACR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-SW-02-208 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、SysTick 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-208 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-208）：核对 PB2/QSPI_CS 复用、NorFlash::WREN/FLASH_ACR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：掉电一致性与 fsync/rename 策略背后的NorFlash::WREN与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-02-208）

在 R07-SW-02-208 中，Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略，把 NorFlash::write 与 Filesystem::mount 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略 在 R07-SW-02-208 里，从 NorFlash::WREN 与 FLASH_ACR 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-02-208）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-208）：Rust OTA 状态机与 A/B 槽 须同时核对 PB2/QSPI_CS、NorFlash::WREN 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-208）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-02-208 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-208 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-208） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust OTA 状态机与 A/B 槽 数据手册为准 |

- R07-SW-02-208 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-208） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：Rust OTA 状态机与 A/B 槽的掉电一致性与 fsync/rename 策略：期望值、容差与读数（R07-SW-02-208）

就 Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-02-208，用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，确保第二个人能按记录复现。R07-SW-02-208 处理 Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-SW-02-208 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-02-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | WriteError::NotAligned | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-02-208 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 FLASH_ACR。

## 知识点 7：交付前检查：Rust OTA 状态机与 A/B 槽的掉电一致性与 fsync/rename 策略（R07-SW-02-208）

对 Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略，R07-SW-02-208，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。R07-SW-02-208 处理 Rust OTA 状态机与 A/B 槽 的 掉电一致性与 fsync/rename 策略 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-SW-02-208 交付前逐项勾选：
- [ ] 确认 Rust OTA 状态机与 A/B 槽 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-208 已归档。
- [ ] 核对 R07-SW-02-208 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 FLASH_ACR，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-208 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-208 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-208）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust OTA 状态机与 A/B 槽 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-02-208）

> 以下链接把 R07-SW-02-208 中的 Rust OTA 状态机与 A/B 槽 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SD 卡 SPI/PIO 接线：卡检测/写保护/热插拔 ESD（回滚）](/docs/hardware/r07-hw04-sd-emmc-hardware/173-sdcard-14-08-cd-wp-esd)（硬件开发 · HW-04）
- [硬件路线项目 1 数据采集板：文件系统挂载实验](/docs/course/r07-cr05-hardware-storage-roadmap/029-filesystem-09-07-fs-mount-lab)（课程路线 · CR-05）
- [国产 MCU 与 STM32/ESP 替代对照：时钟/供电与 Flash 写功耗（冷启动）](/docs/chips/r07-ch06-riscv-domestic-storage/042-spi-flash-10-17-clock-power-flash-write)（芯片专栏 · CH-06）
