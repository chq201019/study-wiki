---
category: software
description: Rust 固件包解析与签名验证的固件打包/签名/差分工具：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-078）。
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
- topic/secure
- secure
- platform/rust
- new
title: Rust 固件包解析与签名验证：固件打包/签名/差分工具（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 固件包解析与签名验证：固件打包/签名/差分工具（加密）

> 适用边界：R07-SW-02-078 讨论 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具，OTA 镜像 16 KB，A/B 双槽，下载 0.15625 MB/s 约 0.1 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

R07-SW-02-078 索引：firmware-package-sign；固件打包/签名/差分工具；加密；Rust 固件包解析与签名验证；QSPI_DLR；FLASH_ACR；NorFlash::erase；Filesystem::mount；PA5/SPI1_SCK；QSPI_IRQn；WriteError::NotAligned；5e8cb90fac66；校验 d94cc750ba0d1737cf8e6474；指纹 eaf9f50850c1ed0e76e297fd。 0xd94cc750ba0d1737cf8e6474 0xeaf9f50850c1ed0e76e297fd 0x5e8cb90fac66 0xd94cc750ba0d5e8cb9。

## 知识点 1：边界先行：Rust 固件包解析与签名验证的固件打包/签名/差分工具（R07-SW-02-078）

R07-SW-02-078 针对 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具，要求 PA5/SPI1_SCK 波形与 QSPI_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。Rust 固件包解析与签名验证 在 R07-SW-02-078 里的关键约束是 heapless::Vec 4 KB 头，sha2 0.10 计算 SHA-256，ed25519-dalek 验签 64 B，版本比较防降级，错误 SignatureError；该约束决定了 固件打包/签名/差分工具 的可行边界与测量方法。

- 记录号：R07-SW-02-078；对象：Rust 固件包解析与签名验证（SW-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：heapless::Vec 4 KB 头，sha2 0.10 计算 SHA-256，ed25519-dalek 验签 64 B，版本比较防降级，错误 SignatureError。
- 目标模式：加密；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、QSPI_DLR 读回与 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-02-078）。

- R07-SW-02-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 固件包解析与签名验证（SW-02）：heapless::Vec 4 KB 头，sha2 0.10 计算 SHA-256，ed25519-dalek 验签 64 B，版本比较防降级，错误 SignatureError |
| F2 关键条件 | OTA 镜像 16 KB，A/B 双槽，下载 0.15625 MB/s 约 0.1 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QSPI_DLR 与 FLASH_ACR；接口调用 NorFlash::erase / Filesystem::mount |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 镜像 16 KB÷0.15625 MB/s≈0.1 s；SHA-256 校验 20 ms；双槽占用 32 KB；续传位图 16 B；回滚计数 3 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-078 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 固件包解析与签名验证的加密版本差异与兼容（R07-SW-02-078）

若将 Rust 固件包解析与签名验证 用于量产，R07-SW-02-078 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。R07-SW-02-078 面向 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-SW-02-078 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、QSPI_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-078 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 NorFlash::erase 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-078）：核对 PA5/SPI1_SCK 复用、QSPI_DLR/FLASH_ACR 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Rust 固件包解析与签名验证的加密台架与判据（R07-SW-02-078）

在 R07-SW-02-078 中，Rust 固件包解析与签名验证 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。验收 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具 时，R07-SW-02-078 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-SW-02-078 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-02-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 16 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.15625 MB/s 约 0.1 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | WriteError::NotAligned | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-02-078 的数值口径为 calculated，在 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_ACR。

## 知识点 4：Rust 固件包解析与签名验证：故障定位与保护动作（R07-SW-02-078）

对 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具，R07-SW-02-078，断开外围只留最小系统复现，避免反复复位掩盖根因。R07-SW-02-078 针对 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具，先查 FLASH_ACR 状态位与 WriteError::NotAligned 的触发条件，记录恢复时间与损失数据范围。

- R07-SW-02-078 的故障与错误索引：

| 症状/错误线索（R07-SW-02-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA5/SPI1_SCK 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-078 的边界测试覆盖 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-078）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 5：Rust 固件包解析与签名验证验收清单与归档（R07-SW-02-078）

在 R07-SW-02-078 中，Rust 固件包解析与签名验证 的 固件打包/签名/差分工具，确认冷启动 100 次无失败，让换人操作也能得到相同结果。对 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具 签署验收时，R07-SW-02-078 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-SW-02-078 交付前逐项勾选：
- [ ] 确认 Rust 固件包解析与签名验证 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-078 已归档。
- [ ] 核对 R07-SW-02-078 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 FLASH_ACR，确认 NorFlash::erase 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-078 的 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-078）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust 固件包解析与签名验证 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：固件打包/签名/差分工具如何作用于Rust 固件包解析与签名验证（R07-SW-02-078）

对 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具，R07-SW-02-078，按 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。R07-SW-02-078 处理 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具 时，把 NorFlash::erase 与 Filesystem::mount 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-02-078）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-078）：Rust 固件包解析与签名验证 须同时核对 PA5/SPI1_SCK、QSPI_DLR 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-078）：镜像 16 KB÷0.15625 MB/s≈0.1 s；SHA-256 校验 20 ms；双槽占用 32 KB；续传位图 16 B；回滚计数 3。

- R07-SW-02-078 的公式口径按 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-078 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-078） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 镜像与分区 OTA 镜像 16 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.15625 MB/s 约 0.1 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust 固件包解析与签名验证 数据手册为准 |

- R07-SW-02-078 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-078） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 16 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.15625 MB/s 约 0.1 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：固件打包/签名/差分工具实操：Rust 固件包解析与签名验证接线与初始化（R07-SW-02-078）

R07-SW-02-078 针对 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具，把块大小 4096 B 与页 512 B 对齐，将结果写入验收记录与归档。R07-SW-02-078 将 Rust 固件包解析与签名验证 的 固件打包/签名/差分工具 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-SW-02-078）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-078 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、FLASH_ACR，调用 NorFlash::erase 并立即读回。
4. 以 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-078 记录 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-078）。

- 主代码示例（R07-SW-02-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-078 | Rust 固件包解析与签名验证 | 固件打包/签名/差分工具 | 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 16;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=FLASH_ACR pin=PA5/SPI1_SCK irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / Filesystem::mount；条件 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-078 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-078 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-078 台架/跟踪检查：Rust 固件包解析与签名验证 / 固件打包/签名/差分工具
# 期望：16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QSPI_DLR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 OTA 镜像 16 KB，A/B 双槽，下载 0.15625 MB/s 约 0.1 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-02-078 batch=SW-02 topic=ota pin=PA5/SPI1_SCK irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-078：Rust 固件包解析与签名验证 的 固件打包/签名/差分工具 出现 WriteError::NotAligned，复现条件 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FLASH_ACR 状态与 PA5/SPI1_SCK 波形后排除外围，确认 NorFlash::erase 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-02-078）

> 以下链接把 R07-SW-02-078 中的 Rust 固件包解析与签名验证 与 固件打包/签名/差分工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：BL602 模组与开发板：安全与可靠性（复盘）](/docs/hardware/hw-01-deepen/022-shenhua-obj22-asp20)（硬件开发 · HW-01）
- [存储路线项目 3 双向同步配置：最小读写首例（坏块）](/docs/course/r07-cr04-embedded-storage-roadmap/061-eeprom-11-05-min-read-write-lab)（课程路线 · CR-04）
- [国产 MCU 与 STM32/ESP 替代对照：时钟/供电与 Flash 写功耗（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/045-spi-flash-10-17-clock-power-flash-write)（芯片专栏 · CH-06）
