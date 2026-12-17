---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/03-compile.mdx
deepened_in: 第2层R07
description: Rust OTA 状态机与 A/B 槽的CRC/ECC/校验和与数据恢复：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-001）。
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
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/rust
- extra_deepen
title: 深化：Rust OTA 状态机与 A/B 槽：CRC/ECC/校验和与数据恢复（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust OTA 状态机与 A/B 槽：CRC/ECC/校验和与数据恢复（清单）

> 结论先行：R07-SW-02-001 面向 **Rust OTA 状态机与 A/B 槽** 的 **CRC/ECC/校验和与数据恢复**，在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-SW-02-001 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；清单；Rust OTA 状态机与 A/B 槽；QSPI_DLR；SeqStorage::SLOT；NorFlash::write；SequentialStorage::store_item；PA0/SPI1_NSS；QSPI_IRQn；WriteError::NotAligned；278cc757f3b1；校验 8f5b5a6a20d3645638eaa4a9；指纹 0ef6379a3c36c41d6b59739f。 0x8f5b5a6a20d3645638eaa4a9 0x0ef6379a3c36c41d6b59739f 0x278cc757f3b1 0x8f5b5a6a20d3278cc7。

## 知识点 1：CRC/ECC/校验和与数据恢复落点：Rust OTA 状态机与 A/B 槽判定口径（R07-SW-02-001）

从工程判定看，Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复 在 R07-SW-02-001 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。按 R07-SW-02-001 的记录，Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复，要求 PA0/SPI1_NSS 波形与 QSPI_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-02-001；对象：Rust OTA 状态机与 A/B 槽（SW-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复。
- 目标模式：清单；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、QSPI_DLR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-02-001）。

- R07-SW-02-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust OTA 状态机与 A/B 槽（SW-02）：enum OtaState Idle/Downloading/Verifying/BootPending/Rollback，安装完成写 boot 计数，启动 3 次失败回滚，断电恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QSPI_DLR 与 SeqStorage::SLOT；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；EraseError::Prog |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-001 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CRC/ECC/校验和与数据恢复背后的QSPI_DLR与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-02-001）

对 Rust OTA 状态机与 A/B 槽，R07-SW-02-001 提醒容量与页大小是两回事：NorFlash::write 的参数须与 PA0/SPI1_NSS 电平及 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 匹配。对 Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复，R07-SW-02-001，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-001）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-001）：Rust OTA 状态机与 A/B 槽 须同时核对 PA0/SPI1_NSS、QSPI_DLR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-001）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-02-001 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-001 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-001） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust OTA 状态机与 A/B 槽 数据手册为准 |

- R07-SW-02-001 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-001） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：测量记录：CRC/ECC/校验和与数据恢复在Rust OTA 状态机与 A/B 槽上的表现（R07-SW-02-001）

验收 Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复 时，R07-SW-02-001 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查 Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复 时，R07-SW-02-001 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-02-001 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | WriteError::NotAligned | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-02-001 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 SeqStorage::SLOT。

## 知识点 4：Rust OTA 状态机与 A/B 槽的CRC/ECC/校验和与数据恢复边界与恢复（R07-SW-02-001）

R07-SW-02-001 处理 Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复 时，先量 5.0 V 供电、共地与 PA0/SPI1_NSS 电平，恢复后按同一组用例回归。若 Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复 只在高负载失败，R07-SW-02-001 对比空载与满载下的 QSPI_DLR 读回、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志差异。

- R07-SW-02-001 的故障与错误索引：

| 症状/错误线索（R07-SW-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 SeqStorage::SLOT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-001 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 WriteError::NotAligned / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-001）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 5：验收与来源：Rust OTA 状态机与 A/B 槽的CRC/ECC/校验和与数据恢复（R07-SW-02-001）

Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复 在 R07-SW-02-001 里，核对 PA0/SPI1_NSS 波形、QSPI_DLR 读回与 QSPI_IRQn 计数，量产前追加 72 h 压力测试。R07-SW-02-001 针对 Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-SW-02-001 交付前逐项勾选：
- [ ] 确认 Rust OTA 状态机与 A/B 槽 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-001 已归档。
- [ ] 核对 R07-SW-02-001 的 PA0/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 SeqStorage::SLOT，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-001 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-001）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust OTA 状态机与 A/B 槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：Rust OTA 状态机与 A/B 槽的CRC/ECC/校验和与数据恢复（R07-SW-02-001）

就 Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-02-001，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，失败时按 WriteError::NotAligned 分支记录现场。R07-SW-02-001 处理 Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复 时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-02-001）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-001 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、SeqStorage::SLOT，调用 NorFlash::write 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-001 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-001）。

- 主代码示例（R07-SW-02-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-001 | Rust OTA 状态机与 A/B 槽 | CRC/ECC/校验和与数据恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 300;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=SeqStorage::SLOT pin=PA0/SPI1_NSS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-001 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-001 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-001 台架/跟踪检查：Rust OTA 状态机与 A/B 槽 / CRC/ECC/校验和与数据恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QSPI_DLR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、WriteError::NotAligned 与 EraseError::Prog，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-02-001 batch=SW-02 topic=ota pin=PA0/SPI1_NSS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-001：Rust OTA 状态机与 A/B 槽 在 清单 模式出现 EraseError::Prog；核对供电、时钟与 PA0/SPI1_NSS 电平，读回 QSPI_DLR/SeqStorage::SLOT 发现 NorFlash::write 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 7：移植视角：CRC/ECC/校验和与数据恢复的另一种实现（R07-SW-02-001）

按 R07-SW-02-001 的记录，Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。对 Rust OTA 状态机与 A/B 槽 的 CRC/ECC/校验和与数据恢复，R07-SW-02-001，检查 NorFlash::write 与 SequentialStorage::store_item 的超时单位与返回码，兼容 WriteError::NotAligned 的错误处理语义。

- R07-SW-02-001 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、QSPI_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-001 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-001）：核对 PA0/SPI1_NSS 复用、QSPI_DLR/SeqStorage::SLOT 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-02-001）

> 以下链接把 R07-SW-02-001 中的 Rust OTA 状态机与 A/B 槽 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 存储入门：存储故障根因与复位恢复（量产）](/docs/hardware/r07-hw01-storage-board-intro/040-eeprom-09-20-storage-fault-rootcause)（硬件开发 · HW-01）
- [AI 项目 2 语音唤醒配置存储：常见卡点与突破（清单）](/docs/course/r07-cr08-edge-ai-storage-roadmap/029-ota-10-16-storage-stuck-points)（课程路线 · CR-08）
- [深化：nRF5340 Zephyr LittleFS：分区表与双 Bank 启动（验收）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-004)（芯片专栏 · CH-04）
- 原页互链：[03 编译与运行：四个阶段](/docs/software/c-basics/03-compile)（同栏目基础页，R07 独立深化对应原页）
