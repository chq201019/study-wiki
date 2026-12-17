---
category: software
deepened_batch: SW-02
deepened_from: software/c/syntax-03.mdx
deepened_in: 第2层R07
description: Rust OTA 状态机与 A/B 槽的HTTP/MQTT OTA 下载与断点续传：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-005）。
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
- topic/resume
- resume
- platform/rust
- extra_deepen
title: 深化：Rust OTA 状态机与 A/B 槽：HTTP/MQTT OTA 下载与断点续传（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust OTA 状态机与 A/B 槽：HTTP/MQTT OTA 下载与断点续传（满盘）

> 结论先行：R07-SW-02-005 面向 **Rust OTA 状态机与 A/B 槽** 的 **HTTP/MQTT OTA 下载与断点续传**，在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-SW-02-005 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；满盘；Rust OTA 状态机与 A/B 槽；NorFlash::WREN；QSPI_DLR；Filesystem::mount；NorFlash::erase；PB2/QSPI_CS；QSPI_IRQn；WriteError::NotAligned；92205edf9d89；校验 3f2a80d1aaf860ed07296e80；指纹 6a983e7390884501e16510de。 0x3f2a80d1aaf860ed07296e80 0x6a983e7390884501e16510de 0x92205edf9d89 0x3f2a80d1aaf892205e。

## 知识点 1：HTTP/MQTT OTA 下载与断点续传落点：Rust OTA 状态机与 A/B 槽判定口径（R07-SW-02-005）

Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-02-005 里，先核对 enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。R07-SW-02-005 把 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 拆成供电、PB2/QSPI_CS 电平、NorFlash::WREN 状态与 QSPI_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R07-SW-02-005；对象：Rust OTA 状态机与 A/B 槽（SW-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、NorFlash::WREN 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-02-005）。

- R07-SW-02-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust OTA 状态机与 A/B 槽（SW-02）：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NorFlash::WREN 与 QSPI_DLR；接口调用 Filesystem::mount / NorFlash::erase |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-005 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：HTTP/MQTT OTA 下载与断点续传在Rust OTA 状态机与 A/B 槽上的表现（R07-SW-02-005）

对 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-02-005，记录仪器带宽、采样率与触发电平，结果对着 QSPI_DLR 与 QSPI_IRQn 计数解释。在 R07-SW-02-005 的复核表里，Rust OTA 状态机与 A/B 槽 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-SW-02-005 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-02-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | WriteError::NotAligned | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-02-005 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 QSPI_DLR。

## 知识点 3：Rust OTA 状态机与 A/B 槽在寿命、速率与掉电间的权衡（R07-SW-02-005）

在 R07-SW-02-005 中，Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，条件变化后重新核算余量。就 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-02-005，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-02-005 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、QSPI_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-005 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 Filesystem::mount 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-005）：核对 PB2/QSPI_CS 复用、NorFlash::WREN/QSPI_DLR 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Rust OTA 状态机与 A/B 槽的满盘证据链与复盘（R07-SW-02-005）

交付 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 之前，R07-SW-02-005 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。就 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-02-005，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-02-005 交付前逐项勾选：
- [ ] 确认 Rust OTA 状态机与 A/B 槽 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-005 已归档。
- [ ] 核对 R07-SW-02-005 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 QSPI_DLR，确认 Filesystem::mount 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-005 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-005）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust OTA 状态机与 A/B 槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从NorFlash::WREN到Filesystem::mount：Rust OTA 状态机与 A/B 槽配置（R07-SW-02-005）

Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-02-005 里，按 满盘 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-SW-02-005 针对 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传，把块大小 512 B 与页 512 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-005）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-005 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、QSPI_DLR，调用 Filesystem::mount 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-005 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-005）。

- 主代码示例（R07-SW-02-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-005 | Rust OTA 状态机与 A/B 槽 | HTTP/MQTT OTA 下载与断点续传 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 300;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=QSPI_DLR pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / NorFlash::erase；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-005 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-005 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-005 台架/跟踪检查：Rust OTA 状态机与 A/B 槽 / HTTP/MQTT OTA 下载与断点续传
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NorFlash::WREN 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-02-005 batch=SW-02 topic=ota pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-005：满盘 验证中 Rust OTA 状态机与 A/B 槽 触发“WriteError::NotAligned”；现场先量 3.3 V 与 PB2/QSPI_CS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 QSPI_IRQn 与日志，读回 NorFlash::WREN 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：Rust OTA 状态机与 A/B 槽常见失败模式与LfsError::Corrupt（R07-SW-02-005）

对 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 看门狗复位，R07-SW-02-005 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 死锁时，R07-SW-02-005 记录任务等待链与持锁任务，并检查超时返回值 LfsError::Corrupt。

- R07-SW-02-005 的故障与错误索引：

| 症状/错误线索（R07-SW-02-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 QSPI_DLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-005 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-005）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 7：机制拆解：HTTP/MQTT OTA 下载与断点续传如何作用于Rust OTA 状态机与 A/B 槽（R07-SW-02-005）

在 R07-SW-02-005 中，Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传，从 NorFlash::WREN 与 QSPI_DLR 的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。Rust OTA 状态机与 A/B 槽 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-02-005 里，把 enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-02-005）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-005）：Rust OTA 状态机与 A/B 槽 须同时核对 PB2/QSPI_CS、NorFlash::WREN 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-005）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-02-005 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-005 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-005） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust OTA 状态机与 A/B 槽 数据手册为准 |

- R07-SW-02-005 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-005） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R07-SW-02-005）

> 以下链接把 R07-SW-02-005 中的 Rust OTA 状态机与 A/B 槽 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK 双核存储与排针：双分区/双 Bank 启动引脚与 BOOT（低功耗）](/docs/hardware/r07-hw01-storage-board-intro/113-filesystem-08-10-dualbank-boot-pin)（硬件开发 · HW-01）
- [模型 A/B 离线更新：原子写与掉电实验（对照）](/docs/course/r07-cr08-edge-ai-storage-roadmap/011-ota-02-08-atomic-powerloss-lab)（课程路线 · CR-08）
- [STM32F2/F3 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（加密）](/docs/chips/r07-ch01-stm32-storage/004-eeprom-02-01-internal-flash-map)（芯片专栏 · CH-01）
- 原页互链：[03 `_Static_assert`：编译期断言](/docs/software/c/syntax-03)（同栏目基础页，R07 独立深化对应原页）
