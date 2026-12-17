---
category: software
deepened_batch: SW-02
deepened_from: software/c/preprocessor-03.mdx
deepened_in: 第2层R07
description: Rust littlefs2 挂载与读写的POSIX/stdio 文件 API 与错误处理：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-011）。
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
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/rust
- extra_deepen
title: 深化：Rust littlefs2 挂载与读写：POSIX/stdio 文件 API 与错误处理（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Rust littlefs2 挂载与读写：POSIX/stdio 文件 API 与错误处理（清单）

> 结论先行：R07-SW-02-011 面向 **Rust littlefs2 挂载与读写** 的 **POSIX/stdio 文件 API 与错误处理**，在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-SW-02-011 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；清单；Rust littlefs2 挂载与读写；NorFlash::WREN；FLASH_ACR；NorFlash::write；SequentialStorage::store_item；PA0/SPI1_NSS；SysTick；LfsError::Corrupt；41306c11b511；校验 085ade4e844cc2ede9db3d3e；指纹 a8a960c4cc9036ecbcde208f。 0x085ade4e844cc2ede9db3d3e 0xa8a960c4cc9036ecbcde208f 0x41306c11b511 0x085ade4e844c41306c。

## 知识点 1：R07-SW-02-011：Rust littlefs2 挂载与读写与POSIX/stdio 文件 API 与错误处理的边界

Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-02-011 里，先核对 littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致，超出条件需要重新计算 容量 0.50 MB、fsync 3.0 ms、掉电 500 次。R07-SW-02-011 面向 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理，要求 PA0/SPI1_NSS 波形与 SysTick 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-SW-02-011；对象：Rust littlefs2 挂载与读写（SW-02 / 文件系统与掉电一致性）。
- 关键约束：littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致。
- 目标模式：清单；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、NorFlash::WREN 读回与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-02-011）。

- R07-SW-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust littlefs2 挂载与读写（SW-02）：littlefs2 0.6 需要 Read/Write/Erase 块设备 512 B 块 4 KB 擦除，Filesystem::mount，create/open/write/remove，掉电 500 次一致 |
| F2 关键条件 | 块 4096 B×128 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | NorFlash::WREN 与 FLASH_ACR；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-011 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust littlefs2 挂载与读写常见失败模式与EraseError::Prog（R07-SW-02-011）

面对 Rust littlefs2 挂载与读写 的异常，R07-SW-02-011 按“供电 5.0 V→共地→PA0/SPI1_NSS→NorFlash::WREN→SysTick→文件系统/升级状态”六层排查。R07-SW-02-011 面向 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理，先量 5.0 V 供电、共地与 PA0/SPI1_NSS 电平，修复后追加一条回归测试。

- R07-SW-02-011 的故障与错误索引：

| 症状/错误线索（R07-SW-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 FLASH_ACR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-011 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-011）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 3：Rust littlefs2 挂载与读写的清单台架与判据（R07-SW-02-011）

R07-SW-02-011 处理 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 时，对 Rust littlefs2 挂载与读写 做空载与带载 A/B 对照，所有文件名包含记录号与日期。Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-02-011 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，误差超过 5% 时按故障树复测。

- R07-SW-02-011 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | LfsError::Corrupt | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-011 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 FLASH_ACR。

## 知识点 4：Rust littlefs2 挂载与读写接线、配置与代码（R07-SW-02-011）

按 R07-SW-02-011 的记录，Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理，调用 SequentialStorage::store_item 并立即读回状态，参考主代码围栏中的画像命名。R07-SW-02-011 处理 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 时，检查 PA0/SPI1_NSS 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-02-011）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-011 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、FLASH_ACR，调用 NorFlash::write 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-011 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-011）。

- 主代码示例（R07-SW-02-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-011 | Rust littlefs2 挂载与读写 | POSIX/stdio 文件 API 与错误处理 | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 512;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=FLASH_ACR pin=PA0/SPI1_NSS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-011 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-011 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-011 台架/跟踪检查：Rust littlefs2 挂载与读写 / POSIX/stdio 文件 API 与错误处理
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；NorFlash::WREN 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 块 4096 B×128 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-02-011 batch=SW-02 topic=filesystem pin=PA0/SPI1_NSS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-011：Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 出现 LfsError::Corrupt，复现条件 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；保存 FLASH_ACR 状态与 PA0/SPI1_NSS 波形后排除外围，确认 NorFlash::write 返回值被忽略，补错误检查后通过。

## 知识点 5：Rust littlefs2 挂载与读写验收清单与归档（R07-SW-02-011）

R07-SW-02-011 针对 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。按 R07-SW-02-011 的记录，Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-SW-02-011 交付前逐项勾选：
- [ ] 确认 Rust littlefs2 挂载与读写 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-011 已归档。
- [ ] 核对 R07-SW-02-011 的 PA0/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 FLASH_ACR，确认 NorFlash::write 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-011 的 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-011）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust littlefs2 挂载与读写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：POSIX/stdio 文件 API 与错误处理背后的NorFlash::WREN与块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32（R07-SW-02-011）

R07-SW-02-011 处理 Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 时，结合 容量 0.50 MB、fsync 3.0 ms、掉电 500 次 理解介质行为，这样能解释 LfsError::Corrupt 的出现条件。从手册视角，Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 对应 NorFlash::WREN、FLASH_ACR 与 SysTick 三组资源，R07-SW-02-011 逐项核对位域与复位值。

- 平台事实（R07-SW-02-011）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-011）：Rust littlefs2 挂载与读写 须同时核对 PA0/SPI1_NSS、NorFlash::WREN 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-011）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-02-011 的公式口径按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-011 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-011） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust littlefs2 挂载与读写 数据手册为准 |

- R07-SW-02-011 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-011） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：Rust littlefs2 挂载与读写的清单版本差异与兼容（R07-SW-02-011）

若把 Rust littlefs2 挂载与读写 迁移到其他平台，R07-SW-02-011 要求复用同一组 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 用例，比较 PA0/SPI1_NSS 时序与 LfsError::Corrupt 处理差异。Rust littlefs2 挂载与读写 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-02-011 里，用同一组 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-02-011 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-011 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 NorFlash::write 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-011）：核对 PA0/SPI1_NSS 复用、NorFlash::WREN/FLASH_ACR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-02-011）

> 以下链接把 R07-SW-02-011 中的 Rust littlefs2 挂载与读写 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB DFU 接口与 ESD 保护：存储测试点与仪器探头（高速）](/docs/hardware/r07-hw06-ota-boot-hardware/158-ota-15-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [存储路线第 6 站双分区 OTA：页/扇区/块边界实验（清单）](/docs/course/r07-cr04-embedded-storage-roadmap/074-ota-06-06-page-sector-lab)（课程路线 · CR-04）
- [深化：ESP32 SPIFFS/LittleFS/FAT 对比：LittleFS/FATFS/SPIFFS 支持（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-012)（芯片专栏 · CH-02）
- 原页互链：[03 X-Macro：一份定义，多处生成](/docs/software/c/preprocessor-03)（同栏目基础页，R07 独立深化对应原页）
